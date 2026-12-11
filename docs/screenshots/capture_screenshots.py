#!/usr/bin/env python3
"""Capture the user-manual screenshots from a running QR Seat Reservation instance.

Read-only: it only opens pages and dialogs and always cancels them, so it never
changes data. Prepare a demo event first (see README.md in this folder).

    pip install playwright && playwright install chromium
    QR_TICKET_VALID=... QR_TICKET_CHECKED_IN=... QR_TICKET_UNPAID=... \
    QR_PORTAL_URL=... QR_PORTAL_PASSWORD=... python docs/screenshots/capture_screenshots.py
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = os.environ.get("QR_BASE_URL", "http://localhost:8080").rstrip("/")
ADMIN = (os.environ.get("QR_ADMIN_USER", "admin"), os.environ.get("QR_ADMIN_PASSWORD", "admin123"))
EVENT = os.environ.get("QR_EVENT", "Riverside Charity Gala 2027")
T_VALID = os.environ.get("QR_TICKET_VALID")
T_IN = os.environ.get("QR_TICKET_CHECKED_IN")
T_UNPAID = os.environ.get("QR_TICKET_UNPAID")
PORTAL_URL = os.environ.get("QR_PORTAL_URL")
PORTAL_PW = os.environ.get("QR_PORTAL_PASSWORD")
RESERVATION = os.environ.get("QR_RESERVATION_TEXT", "Demo family")  # text in the reservation row to open
FAKE_CAMERA = os.environ.get("QR_FAKE_CAMERA")  # optional .y4m used as the camera feed
OUT = Path(os.environ.get("QR_OUT", Path(__file__).resolve().parent.parent / "images" / "screenshots"))
DESKTOP = {"width": 1440, "height": 900}
MOBILE = {"width": 390, "height": 844}
HIDE_DEV = "vaadin-dev-tools, copilot-main {display:none !important}"


def settle(page, ms=700):
    """Wait until Vaadin has no pending server round-trip and the loading bar is gone."""
    try:
        page.wait_for_load_state("networkidle", timeout=1500)
    except Exception:
        pass
    try:
        page.wait_for_function(
            "() => !(window.Vaadin && window.Vaadin.Flow && window.Vaadin.Flow.clients &&"
            " Object.values(window.Vaadin.Flow.clients).some(c => c.isActive && c.isActive()))"
            " && !document.querySelector('.v-loading-indicator[style*=\"display: block\"]')",
            timeout=10000)
    except Exception:
        pass
    page.wait_for_timeout(ms)


def shot(page, name, locator=None):
    page.add_style_tag(content=HIDE_DEV)
    settle(page, 500)
    path = OUT / f"{name}.png"
    (locator or page).screenshot(path=str(path))
    print("saved", path)


def notifications_off(page):
    page.add_style_tag(content="vaadin-notification-card{display:none !important}")


def login(page, user=ADMIN):
    page.goto(BASE + "/login"); settle(page)
    page.fill("input[name=username]", user[0]); page.fill("input[name=password]", user[1])
    page.keyboard.press("Enter"); settle(page, 1000)


def open_event(page):
    page.get_by_text(EVENT, exact=True).first.click(); settle(page, 1500)


def go(page, route, ms=1500):
    page.goto(BASE + route); settle(page, ms)


def dialog(page):
    return page.get_by_role("dialog").last


def desktop(browser):
    ctx = browser.new_context(viewport=DESKTOP, accept_downloads=True)
    page = ctx.new_page()
    # --- login & event selection -------------------------------------------------
    go(page, "/login"); shot(page, "login-page")
    login(page); shot(page, "select-event")
    open_event(page); shot(page, "dashboard-home")
    # --- events -----------------------------------------------------------------------
    go(page, "/events"); shot(page, "events-management")
    page.get_by_role("button", name="New Event").click(); settle(page)
    d = dialog(page)
    d.get_by_label("Event name").fill("Autumn Quiz Night 2027")
    d.get_by_label("Venue").fill("Lindenhof Community Hall")
    shot(page, "event-new-dialog")
    d.get_by_role("button", name="Cancel").click(); settle(page)
    # --- tables, sellers, users ---------------------------------------------------------
    go(page, "/tableManage"); shot(page, "table-management")
    go(page, "/sellerManage"); shot(page, "seller-management")
    page.locator("vaadin-grid-cell-content vaadin-button[title='Manage portal access']").first.click(); settle(page)
    shot(page, "seller-portal-access")
    dialog(page).get_by_role("button", name="Close").click(); settle(page)
    go(page, "/users"); shot(page, "users-management")
    # --- reservations -------------------------------------------------------------------
    go(page, "/reservations"); shot(page, "reservation-management")
    page.get_by_role("button", name="New reservation").click(); settle(page)
    shot(page, "reservation-new-dialog")
    dialog(page).get_by_role("button", name="Cancel").click(); settle(page)
    page.locator("vaadin-grid-cell-content", has_text=RESERVATION).first.click(); settle(page, 1000)
    shot(page, "reservation-details")
    dialog(page).get_by_role("button", name="View Tickets").click(); settle(page, 1500)
    shot(page, "ticket-preview")
    # --- tickets ------------------------------------------------------------------------
    go(page, "/ticket-categories"); shot(page, "ticket-categories")
    go(page, "/ticket-layout-editor", 2500); shot(page, "ticket-layout-editor")
    page.get_by_role("button", name="Preview Real Ticket").first.click(); settle(page, 1500)
    shot(page, "ticket-real-preview")
    page.keyboard.press("Escape"); settle(page)
    go(page, "/settings")
    page.locator("vaadin-tab", has_text="Tickets").click(); settle(page)
    shot(page, "settings")
    # --- floor --------------------------------------------------------------------------
    go(page, "/seatingLayout", 2000); shot(page, "seating-layout")
    go(page, "/floor-layout-editor", 2000); shot(page, "floor-layout-editor")
    # --- reports ------------------------------------------------------------------------
    go(page, "/reports", 2500); shot(page, "reports")
    for selector, name in ((".report-exports", "reports-exports"), (None, "reports-sellers")):
        page.evaluate("""(sel) => {
            const el = sel ? document.querySelector(sel)?.closest('vaadin-details')
                           : [...document.querySelectorAll('*')].find(e => e.childElementCount === 0
                                 && e.textContent.trim() === 'Tickets Sold by Seller');
            el && el.scrollIntoView({block: 'start'});
        }""", selector)
        shot(page, name)
    ctx.close()


def seller_portal(browser):
    if not (PORTAL_URL and PORTAL_PW):
        print("skip seller portal (QR_PORTAL_URL / QR_PORTAL_PASSWORD not set)"); return
    ctx = browser.new_context(viewport=DESKTOP)
    page = ctx.new_page()
    page.goto(PORTAL_URL); settle(page, 1500); shot(page, "seller-portal-login")
    page.locator("input[type=password]").fill(PORTAL_PW)
    page.locator("vaadin-button", has_text="View My Tickets").click(); settle(page, 1500)
    shot(page, "seller-portal-view")
    ctx.close()


def mobile(browser):
    ctx = browser.new_context(viewport=MOBILE, is_mobile=True, has_touch=True, device_scale_factor=2)
    if FAKE_CAMERA:
        ctx.grant_permissions(["camera"], origin=BASE)
    page = ctx.new_page()
    login(page); open_event(page)
    shot(page, "dashboard-mobile")
    go(page, "/checkin", 2500)
    notifications_off(page)
    if FAKE_CAMERA:
        start = page.locator("vaadin-button", has_text="Start camera")
        if start.count():
            start.first.click()
        page.wait_for_timeout(3000)  # let the live camera preview appear
    shot(page, "check-in-page")

    def find(ticket):
        f = page.locator("input[placeholder^='Or type ticket']")
        f.fill(ticket); f.press("Enter"); settle(page, 1000)

    def next_ticket():
        dialog(page).get_by_role("button", name="Next ticket").click(); settle(page)

    for ticket, name in ((T_VALID, "check-in-valid"), (T_UNPAID, "check-in-not-paid")):
        if ticket:
            find(ticket); shot(page, name); next_ticket()
    if T_IN:
        find(T_IN); shot(page, "check-in-already-checked-in")
        dialog(page).get_by_role("button", name="Undo check-in").click(); settle(page)
        shot(page, "check-in-undo-confirm")
        page.get_by_role("button", name="Cancel").last.click(); settle(page)
        next_ticket()
    find("NOPE0000"); shot(page, "check-in-not-valid"); next_ticket()
    ctx.close()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        args = []
        if FAKE_CAMERA:
            args = ["--use-fake-ui-for-media-stream", "--use-fake-device-for-media-stream",
                    f"--use-file-for-fake-video-capture={FAKE_CAMERA}"]
        browser = p.chromium.launch(args=args)
        desktop(browser)
        seller_portal(browser)
        mobile(browser)
        browser.close()


if __name__ == "__main__":
    main()

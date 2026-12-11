# QR Seat Reservation — User Manual

**Version 2.0 · December 2026**

---

## Table of Contents

1. [Overview](#1-overview)
2. [Upgrading to 2.0](#2-upgrading-to-20)
3. [Access & Login](#3-access--login)
4. [Choosing an Event](#4-choosing-an-event)
5. [Navigation](#5-navigation)
6. [Dashboard (Home)](#6-dashboard-home)
7. [Management — Events](#7-management--events)
8. [Management — Reservations](#8-management--reservations)
9. [Management — Tables](#9-management--tables)
10. [Management — Sellers & Seller Portal Access](#10-management--sellers--seller-portal-access)
11. [Management — Users](#11-management--users)
12. [Tickets — Ticket Categories](#12-tickets--ticket-categories)
13. [Tickets — Ticket Layout Editor](#13-tickets--ticket-layout-editor)
14. [Tickets — Settings](#14-tickets--settings)
15. [Floor — Seating Layout](#15-floor--seating-layout)
16. [Floor — Floor Layout Editor (Venue Zones)](#16-floor--floor-layout-editor-venue-zones)
17. [Operations — Check In](#17-operations--check-in)
18. [Operations — Reports & Metrics](#18-operations--reports--metrics)
19. [Seller Portal (for sellers)](#19-seller-portal-for-sellers)
20. [Roles & Permissions](#20-roles--permissions)
21. [Typical Workflow (End-to-End)](#21-typical-workflow-end-to-end)
22. [Troubleshooting](#22-troubleshooting)

---

## 1. Overview

**QR Seat Reservation** is a web-based event seat reservation and check-in system. It manages:

- Several events (campaigns) side by side, each with its own data, and an archive of past events
- Venue tables and seat inventory, plus a floor plan with venue zones (stage, dance floor, bar, …)
- Ticket categories and prices
- Ticket sellers, their sales, and a private **seller portal** for each seller
- Guest reservations with auto-assigned seats
- QR-coded tickets with a visual ticket layout editor, real previews and ZIP downloads
- Mobile-first check-in with a camera QR scanner or manual ticket lookup
- Financial and operational reports with Excel, CSV and PDF exports

The system is designed for phones first and also works on desktop browsers. Browsers only allow camera access
over **HTTPS** (or `http://localhost`), so use HTTPS for QR scanning in production.

> The screenshots in this manual were taken from a running v2.0.0 instance with a fictional demo event
> ("Riverside Charity Gala 2027"). All names in them are made up.

---

## 2. Upgrading to 2.0

> ⚠️ **Back up your database before you start version 2.0 for the first time.**

On its first start, 2.0 runs a one-time **database migration** that converts your data to the multi-event model.
The migration is **irreversible**: it changes and drops columns, and there is no automatic way back to 1.x.
If anything goes wrong you can only recover from your backup.

1. Stop the running 1.x application.
2. Take a full backup, for example: `mysqldump -u <user> -p qr-seat-reservation > backup-before-2.0.sql`.
3. Start 2.0 and watch the log until the application has started.
4. Sign in as an admin. All existing data has been assigned to one event named after your current
   **Settings → Event name**; it stays **ACTIVE** and every existing user is assigned to it.
5. Open **Tickets → Settings** and the **Ticket Layout Editor** and check that the ticket layout and numbering look right.

Other breaking changes in 2.0: the built-in MCP server has been removed, and the application requires Java 25.

---

## 3. Access & Login

Open your browser and navigate to the application URL (e.g. `https://your-domain.example` or the IP address on port 80/443).

You are taken to the **Login** screen. Enter your username and password, then press **Log in**.

![Login page](images/screenshots/login-page.png)

On a fresh installation two accounts are created:

| Default Username | Password      | Role      |
|------------------|---------------|-----------|
| `admin`          | `admin123`    | ADMIN     |
| `entrance`       | `entrance123` | ENTRANCE  |

> **Security note:** Change the default passwords immediately after first login via **Management → Users**.

If your credentials are wrong, an error message appears. Re-enter and try again.

---

## 4. Choosing an Event

After signing in, every user must **choose an event** before any page opens. There is no default event.

![Choose your event](images/screenshots/select-event.png)

- **Admins** see every event that is not archived (DRAFT and ACTIVE), plus a **Manage events** link.
- **Other users (e.g. ENTRANCE)** only see the non-archived events **assigned to them** in **Management → Users**.
  A user with no assignment cannot open any event page.

Tap an event card to open it. The selected event is shown in the top bar; tap the **event chip** (or use
**Switch event** in the user menu) to pick another one. Archived events are never listed here; admins open them
from **Management → Events**.

---

## 5. Navigation

The app uses a dark theme designed for phones first.

| Area | Description |
|------|-------------|
| **Top bar** | Menu (☰), app name, the **current event chip** (tap it to switch event) and your user menu |
| **Left drawer** | All pages, grouped by section. On phones it slides in from the left and closes after you pick a page |
| **Bottom tab bar** *(phones only)* | Home, Bookings *(admin)*, Scan, Seats and Reports *(admin)* — one tap away with your thumb |
| **Page area** | Content of the selected page |

### Navigation sections

**Main** — Home (event dashboard)

**Management** *(ADMIN only)* — Events, Reservations, Tables, Sellers, Users

**Tickets** *(ADMIN only)* — Ticket Categories, Ticket Layout Editor, Settings

**Floor** — Seating Layout, Floor Layout Editor *(ADMIN only)*

**Operations** — Check In, Reports *(ADMIN only)*

### Signing out

Open the user menu (your initials, top-right) and choose **Sign out**. Confirm in the dialog. The same menu offers **Switch event**.

---

## 6. Dashboard (Home)

The Home view gives a real-time snapshot of the selected event.

![Dashboard (desktop)](images/screenshots/dashboard-home.png)

| Block | What it shows |
|-------|---------------|
| **Event card** | Name, status, countdown ("in 99 days"), venue and date, the **occupancy ring** (reserved seats out of sellable seats) and the main actions **Scan tickets** and **New reservation** |
| **Key figures** | **Tickets sold** and **Checked in**; admins also see money **Collected** (paid and checked-in tickets) and **Outstanding** (unpaid tickets) |
| **Seat status** | Available, Reserved, Checked in and Blocked seats as a bar |
| **Ticket inventory** | Generated, Assigned and Remaining tickets; warns when tickets are running out and counts invitation tickets |
| **Get this event ready** *(admins, until done)* | Checklist: generate tickets, add tables, add sellers, first reservation |
| **Quick actions** | Shortcuts to Check in, Seating, Reports, Reservations, Tables, Sellers, Ticket design and Events |
| **Tables** | One card per table with its seat counts (swipe sideways on phones) |
| **Recent reservations** | The latest bookings |
| **Sales by category / Top sellers** *(admins)* | Revenue split; entrance staff see **Door progress** instead |

On a phone the same dashboard is stacked vertically and the bottom tab bar is always visible:

<img src="images/screenshots/dashboard-mobile.png" alt="Dashboard on a phone" width="300">

---

## 7. Management — Events

> **Role required:** ADMIN (menu **Management → Events**)

The system can run **several events at the same time** and keeps every previous event. Every event has its own
settings and ticket template, tickets, ticket categories, tables, seats, floor layout, venue zones, sellers,
reservations and reports. User logins (admin / entrance) are shared by all events.

![Events](images/screenshots/events-management.png)

### Event statuses

| Status | Meaning |
|--------|---------|
| **DRAFT** | Being prepared. Admins can set it up (tables, sellers, tickets, …). Check-in is not possible. |
| **ACTIVE** | A running event. Several events can be active at once; check-in works for the event selected after login. |
| **ARCHIVED** | Finished. **Read-only**: reports and exports stay available; no changes, no check-in. Seller portal links stop working. |

Each card shows the status, the badge **Open in your session** for the event you are working on, the date, venue,
number of tickets and creation time, and the actions **Open**, **Edit** (pencil), **Activate** (drafts) and **Archive**.

### Creating an event

1. Click **New Event**.
2. Enter **Event name**, **Venue** and **Event date**.
3. Optionally choose an event to **Copy setup from** and tick what to copy: ticket template & layout settings,
   ticket categories & prices, tables/seats & floor layout, sellers. Tickets and reservations are never copied.
   Copied sellers get **new** portal links (same password) — send them the new links.
4. Click **Create**. The new event starts as a **DRAFT**.

![New event dialog](images/screenshots/event-new-dialog.png)

### Preparing and activating an event

1. Click **Open** on the draft to work on it (only your own session switches).
2. Assign the event to the entrance users in **Users** so they can select it.
3. Generate tickets (**Settings → Tickets**), design the ticket (**Ticket Layout Editor**), add tables and sellers.
4. Back in **Events**, click **Activate** and type the event name to confirm. Other active events stay active;
   tick **Also archive the currently active event(s)** if the previous event is over.

### Viewing a past event

Click **Open** on an archived event to view its reservations, seating and reports (read-only).
Use **Switch event** in the header to return.

### Security notes

- Ticket numbers are unique across **all** events, so a QR code from a previous event is always rejected at a later event.
- Check-in works only for ACTIVE events, and only for tickets of the event selected in that session. A ticket
  of another event is shown as "belongs to a different event".
- Only admins can manage events. Non-admin users can only select events assigned to them, never archived ones.

---

## 8. Management — Reservations

> **Role required:** ADMIN

A reservation groups one or more seats together under a single booking reference. Seats are auto-assigned from the selected table.

![Reservations](images/screenshots/reservation-management.png)

The grid shows Reference #, Status, Seller, Description, Table and No. of seats. Type in the search box to filter
by reference number, seller name, description or status.

### Creating a reservation

1. Click **New reservation**.
2. Complete the form:

   | Field | Description |
   |-------|-------------|
   | Table | The table to assign seats from. The label below shows how many seats are still available |
   | Seller | The seller handling this booking |
   | FULL tickets | Number of full-price seats |
   | HALF tickets | Number of half-price seats |
   | INVITATION tickets (complimentary) | Free seats — auto-marked PAID, excluded from revenue |
   | Description | Optional note (guest name, group, etc.) |

3. Click **Save**. The system auto-assigns available seats from the chosen table, generates a unique reference
   number and assigns a pre-generated QR ticket to each seat.

![Create reservation dialog](images/screenshots/reservation-new-dialog.png)

### Reservation details

Click any row to open the **Reservation details** dialog. It shows the payment summary (e.g. "PAID (4/4 paid)"),
the booking fields and one row per seat with seat number, ticket type, ticket number, status and buyer name.

![Reservation details](images/screenshots/reservation-details.png)

From here you can:

- **Mark ALL as PAID** — confirms payment for every ticket of the booking (a confirmation dialog appears).
  Single tickets can be marked paid from their row.
- **View Tickets** — browse the real ticket images one by one, and **Download this ticket**.
- **Download Tickets** — download all ticket images of the reservation as one **ZIP** file
  (named after seller, table and number of tickets).
- **Delete** — remove the reservation and release its seats.

![Ticket preview](images/screenshots/ticket-preview.png)

### Reservation statuses

| Status | Meaning |
|--------|---------|
| PAYMENT_PENDING | Created, not yet paid — shown as **NOT PAID** at the door |
| PAID | Payment confirmed — check-in is enabled |

Each ticket (seat) of a reservation also has its own status: PAYMENT_PENDING, PAID or **CHECKED_IN** once the guest has entered.

---

## 9. Management — Tables

> **Role required:** ADMIN

Tables represent physical seating areas in the venue. Each table contains a number of seats.

![Table settings](images/screenshots/table-management.png)

### Viewing tables

All configured tables are listed with: Table name, Description, Total seats, Available, Unavailable, Reserved.
Use the **search box** to filter by name or description.

### Adding a table

1. Click **Add table**.
2. Fill in **Table name**, **Table description**, **Total number of seats**, **Number of available seats**
   (seats that can be reserved) and **Number of unavailable seats** (blocked or unusable seats).
3. Click **Save**.

The system auto-creates individual seat records for the table. New tables appear on the floor plan, where you
can drag them into place (see section 16).

### Editing / Deleting

Right-click a row and choose **Edit** or **Delete**. A confirmation dialog prevents accidental deletion.

> **Note:** Deleting a table that has active reservations will fail. Cancel those reservations first.

---

## 10. Management — Sellers & Seller Portal Access

> **Role required:** ADMIN

Sellers are agents or staff responsible for selling tickets. Every reservation must be linked to a seller.

![Seller settings](images/screenshots/seller-management.png)

### Adding a seller

1. Click **Add seller**.
2. Fill in: Name *(required)*, Address, Email, Phone Number, Description.
3. Click **Save**.

Right-click a row and choose **Edit** or **Delete**. The search box filters on name, email, address and description.

### Giving a seller portal access

Each seller can get a **private portal link** protected by a **portal password**, where they see their own
reservations and check-ins (see section 19). The **Seller Portal** column shows **None** or **Active**.

1. Click the key icon in the **Seller Portal** column.
2. Enter a **New password** and **Confirm password** (at least 4 characters), then click **Set Password**.
3. The **Portal link** is shown and copied to your clipboard. Send the link and the password to the seller
   over separate channels.

![Seller portal access dialog](images/screenshots/seller-portal-access.png)

Click **Revoke Access** to disable the link immediately. Setting a new password keeps the link working with the new password.
Portal links of archived events stop working, and sellers copied into a new event get a new link.

---

## 11. Management — Users

> **Role required:** ADMIN

Manage system login accounts.

![Users](images/screenshots/users-management.png)

### Adding a user

1. Click **New**.
2. Enter: Username, New Password, Role, Enabled (checkbox) and **Assigned events** — the events this user can
   select after login. Admins can always access all events.
3. Click **Save**.

### Editing / Deleting a user

Click a row to open the **Edit user** dialog. You can change the password, role, enabled status and assigned
events, or click **Delete** (confirmation required). Removing an assignment takes effect immediately for logged-in users.

### Roles

| Role | Access |
|------|--------|
| ADMIN | Full access to all sections and all events |
| ENTRANCE | Home, Check In and Seating Layout for the events assigned to them (no revenue or reports) |

---

## 12. Tickets — Ticket Categories

> **Role required:** ADMIN

Ticket categories define the price tiers for seats in a reservation. Each event has its own categories and prices.

![Ticket categories](images/screenshots/ticket-categories.png)

### Default categories

| Category | Default price | Notes |
|----------|--------------|-------|
| FULL | 1000.00 | Standard full-price ticket — set your own price |
| HALF | 500.00 | Half-price ticket — set your own price |
| INVITATION | 0.00 | Complimentary, excluded from revenue |
| STAFF | 0.00 | Staff pass |

### Adding a custom category

1. Click **Add Category**.
2. Fill in: Category Name, Price, Description, Active.
3. Click **Save**.

### Editing / Deactivating

Click the pencil icon on any row to change the price or description. Deactivating a category (unchecking
**Active**) hides it from reservation forms without deleting it. The bin icon deletes a category.

---

## 13. Tickets — Ticket Layout Editor

> **Role required:** ADMIN

The Ticket Layout Editor is where you design the QR ticket. It shows your ticket background with three
draggable elements: the **QR code**, the **ticket number** and the **table/seat label**.

![Ticket Layout Editor](images/screenshots/ticket-layout-editor.png)

### Designing the ticket

1. Upload your ticket design (PNG or JPEG) in the **Base image & actions** card.
2. Drag the QR code, ticket number and table/seat label onto the right place on the ticket. Positions are saved
   when you drop them. Tick **Snap to grid (5px)** for precise alignment and use the zoom selector (**Fit screen**) to zoom.
3. Fine-tune in the side panel: QR size (scale) and QR border (quiet zone), ticket number font size and colour,
   table/seat font size and colour, and **Match X / Match Y to QR** to align text with the QR code.
4. Enter **Preview sample values** (sample ticket number, table, seat; tick **Preview as Standing ticket** for
   tickets without a table) to see how the text will look.
5. Click **Save Layout**.

### Preview Real Ticket

**Preview Real Ticket** renders a ticket with the same engine that produces the final images, so what you see is
exactly what guests receive.

![Real ticket preview](images/screenshots/ticket-real-preview.png)

### Regenerate All Tickets

After changing the layout or the background, click **Regenerate All Tickets** and confirm. This saves the layout and
re-renders every ticket — unused ones and already reserved ones (with their table/seat). QR codes, ticket numbers and
status stay the same, so tickets already sent to guests remain valid.

---

## 14. Tickets — Settings

> **Role required:** ADMIN

Settings hold the event metadata, the seating layout grid and the ticket numbering.

![Settings — Tickets tab](images/screenshots/settings.png)

| Tab | Fields |
|-----|--------|
| **General** | Event name and Venue (printed on tickets and shown in the app) |
| **Layout** | Table size, Seat size and No. of columns for the **Seating Layout** view |
| **Ticket Layout** | A shortcut to the **Ticket Layout Editor**, where QR position, font sizes and colours are managed |
| **Tickets** | Ticket prefix (e.g. `RCG`), No. of digits, Max no. of tickets, plus **Preview Generated Tickets** and **Generate Tickets** |

### Generating tickets

Tickets are pre-generated so that they can be assigned and downloaded immediately after a booking.
On the **Tickets** tab, check the prefix and number of digits and click **Generate Tickets**. The summary shows how
many tickets exist and how many are still available. If unused tickets have an old number format, you are asked
whether to replace them; tickets already assigned to reservations are never changed.

Click **Save Layout** to save changes on the other tabs.

---

## 15. Floor — Seating Layout

> **Role required:** ADMIN or ENTRANCE

A live visual map showing all tables and their individual seats colour-coded by status.

![Seating layout](images/screenshots/seating-layout.png)

### Seat colour legend

| Colour | Status |
|--------|--------|
| Green | Available |
| Red | Reserved |
| Blue | Checked-in |
| Grey | Unavailable |

Click **Download Layout** to save the current map as a PNG image (timestamped filename).
The map is arranged as a grid; the number of columns and tile sizes are configured in **Settings → Layout**.

---

## 16. Floor — Floor Layout Editor (Venue Zones)

> **Role required:** ADMIN

The Floor Layout Editor is a floor plan of the venue. It shows the tables with their seats (coloured by status) and
**venue zones** such as the stage, dance floor or bar.

![Floor Layout Editor](images/screenshots/floor-layout-editor.png)

### Arranging the floor

- **Drag tables and zones** directly on the canvas to reposition them. Positions are saved when you drop them.
- Click **Download PNG** to export the floor plan.

### Venue zones

1. Click **Add Zone** (or click a zone in the list to edit it).
2. In **Zone Details**, enter a **Label**, choose a **Type** — Stage, Dance Floor, Bar, Standing or Custom — and set
   **X**, **Y**, **Width**, **Height**, **Rotation (°)** and **Colour (hex)**.
3. Click **Save Zone**. **Delete** removes the zone, **Clear** empties the form.

---

## 17. Operations — Check In

> **Role required:** ADMIN or ENTRANCE

The Check In view is used at the entrance to scan guest tickets and mark them as checked in. It is designed for
a phone held in one hand.

<img src="images/screenshots/check-in-page.png" alt="Check-in page with the camera scanner" width="300">

### Top of the page

- **Summary counters** — Checked in, Paid (not arrived) and Unpaid tickets for the selected event.
- **Scan ticket** card — the live camera scanner. The badge counts check-ins made **on this device**. Use
  **Start camera / Stop camera** and **Flip** (switch between back and front camera).
- **Manual entry** — type a ticket number (or part of it) and press **Find**. If several tickets match, tap the right one.
- **Find by table or seller** — list tickets by table or seller.
- **Recent check-ins** — the latest check-ins with a filter box; tap the refresh icon to reload.

### Result cards

When a ticket is scanned or found, a result card slides up. It shows the ticket number, **Table** and **Seat**,
type, seller and buyer, and — for group bookings — all tickets of the **same booking** as chips.

| Result | Meaning | Actions |
|--------|---------|---------|
| **VALID — PAID** (green) | Ready to check in | **CHECK IN**, or **Check in all N paid tickets** of the booking |
| **ALREADY CHECKED IN** (grey) | Ticket was used, with the entry time | **Undo check-in** |
| **NOT PAID** (orange) | Reservation is not paid | Admins: **Mark paid & check in**. Entrance staff: send the guest to the organiser |
| **NOT VALID** (red) | Unknown ticket, never sold, or a ticket of a different event | — |

Every card has **Next ticket**, which closes it and returns to the scanner.

<p>
<img src="images/screenshots/check-in-valid.png" alt="VALID — PAID" width="220">
<img src="images/screenshots/check-in-already-checked-in.png" alt="ALREADY CHECKED IN" width="220">
<img src="images/screenshots/check-in-not-paid.png" alt="NOT PAID" width="220">
<img src="images/screenshots/check-in-not-valid.png" alt="NOT VALID" width="220">
</p>

### Undoing a check-in

Mistakes can be reversed: open the ticket, tap **Undo check-in** and confirm. The ticket is marked as not arrived (PAID) again.

<img src="images/screenshots/check-in-undo-confirm.png" alt="Undo check-in confirmation" width="300">

### Behaviour to know

- The same code held in front of the camera is not re-processed for a few seconds, and a ticket just checked in on
  this device is ignored for 8 seconds, so guests don't see a false "already checked in".
- Status is reloaded on every scan, so check-ins made at other gates are always visible.

### Camera tips

- Browsers only allow camera access over **HTTPS** (or `http://localhost`).
- If the camera is blocked, allow it in the browser's site settings and tap **Try again**. If no camera is available,
  type the ticket number instead.
- The camera stops automatically when the page is hidden and restarts when you return.

---

## 18. Operations — Reports & Metrics

> **Role required:** ADMIN

Provides financial summaries, operational statistics and exports for the selected event. Click **Refresh** to
reload all figures.

![Reports & Metrics](images/screenshots/reports.png)

### Metric cards

| Section | Contents |
|---------|----------|
| **Financial Metrics** | Total revenue, tickets sold, complimentary (INVITATION) tickets, average ticket price |
| **Analytical Dashboard** | Checked-in tickets, check-in rate, available seats, revenue per paid ticket |
| **Revenue by Category** | Tickets, revenue and share per ticket category |
| **Seat Metrics** | Total, occupied and unavailable seats, occupancy |
| **Reservation Metrics** | Reservation counts by status |

### Downloads (Excel · CSV · PDF)

Each report can be downloaded as **Excel**, **CSV** or **PDF**:

| Report | Contents |
|--------|----------|
| Ticket List | Every reserved ticket with seat, category, price and status |
| Seller Sales | Per-seller totals and every ticket they sold |
| Check-in List | All checked-in tickets, newest first |
| Seller Check-ins | Per-seller arrivals and checked-in tickets |

![Report downloads and seller sales](images/screenshots/reports-exports.png)

### Seller sections

- **Tickets Sold by Seller** — reserved, paid and unpaid tickets and revenue per seller. Tap a seller to see the ticket numbers.
- **Seller Check-ins** — arrivals out of paid tickets per seller, with a progress bar.
- **Checked-In Tickets** — every checked-in ticket, newest first, with a search box.

![Seller sales and check-ins](images/screenshots/reports-sellers.png)

---

## 19. Seller Portal (for sellers)

Sellers don't need a login account. An admin sends them a **private portal link** and a **portal password**
(see section 10).

1. Open the portal link in any browser.
2. Enter the portal password and click **View My Tickets**.

![Seller portal login](images/screenshots/seller-portal-login.png)

The portal shows the seller's own figures — reservations, total seats, paid reservations and checked-in
seats — and a list of their reservations with status, seats, description and check-ins (e.g. "2 / 4 in").
Click **Logout** when done.

![Seller portal view](images/screenshots/seller-portal-view.png)

The portal is read-only. A link stops working when the admin revokes it or when the event is archived; the
message "This portal link is invalid or has been revoked" is shown.

---

## 20. Roles & Permissions

| Feature | ADMIN | ENTRANCE |
|---------|-------|----------|
| Choose event | All non-archived events | Assigned events only |
| Home dashboard | ✅ (with money figures) | ✅ (door progress) |
| Events | ✅ | ❌ |
| Reservations | ✅ | ❌ |
| Tables | ✅ | ❌ |
| Sellers & portal access | ✅ | ❌ |
| Users | ✅ | ❌ |
| Ticket Categories | ✅ | ❌ |
| Ticket Layout Editor | ✅ | ❌ |
| Settings | ✅ | ❌ |
| Seating Layout | ✅ | ✅ |
| Floor Layout Editor | ✅ | ❌ |
| Check In | ✅ (incl. Mark paid & check in) | ✅ |
| Reports & Metrics | ✅ | ❌ |

---

## 21. Typical Workflow (End-to-End)

### Before the event

1. **Create the event** — Management → Events → **New Event** (optionally copy the setup of a previous event), then **Open** it.
2. **Generate tickets** — Settings → Tickets: check the prefix, then **Generate Tickets**.
3. **Design the ticket** — Ticket Layout Editor: upload your ticket background, drag the QR code, ticket number and
   table/seat label into place, check **Preview Real Ticket**, then **Save Layout**.
4. **Create tables** — Management → Tables. Then arrange them and add venue zones in the **Floor Layout Editor**.
5. **Configure ticket categories** — Ticket Categories. Set the prices for your event.
6. **Create sellers** — Management → Sellers. Give each seller portal access if they should follow their sales.
7. **Assign entrance users** — Management → Users → Assigned events.
8. **Activate the event** — Management → Events → **Activate**.

### Taking reservations

9. Open **Management → Reservations** → **New reservation**.
10. Select the table and seller, enter ticket counts (FULL / HALF / INVITATION) and save.
11. Open the reservation and click **Mark ALL as PAID** once payment is received.
12. Click **Download Tickets** to get the QR tickets as a ZIP to print or send to the guest.

### On event day

13. Staff sign in on their phones, choose the event and open **Check In** (the **Scan** tab).
14. Scan the guest's QR code and tap **CHECK IN** (or **Check in all** for a group).
15. Use **Seating Layout** for a live bird's-eye view of the venue.

### After the event

16. Go to **Reports & Metrics**, click **Refresh** for final totals and download the reports you need.
17. Archive the event in **Management → Events**. It stays available read-only.

---

## 22. Troubleshooting

### Camera does not start

**Cause:** Browsers require HTTPS for camera access, or camera permission was denied.

**Fix:** Access the app via `https://` (not `http://`), allow the camera in the browser's site settings and tap
**Try again**. You can always type the ticket number instead.

### QR code not scanning on iPhone

**Cause:** iOS camera is strict about the QR code quiet zone (white border).

**Fix:** In the **Ticket Layout Editor**, increase the QR size or the QR border, and make sure the ticket background
leaves enough white space around the QR area. Then click **Regenerate All Tickets**.

### Result card shows NOT PAID

**Fix:** Admins can tap **Mark paid & check in**. Otherwise go to **Reservations**, open the reservation and click
**Mark ALL as PAID**.

### Result card shows "belongs to a different event"

**Fix:** The ticket is for another event. Check that you selected the right event (event chip in the top bar).

### Reservation creation fails — "No seats available"

**Fix:** Either choose a different table, or go to **Tables** and add more seats to the existing table.

### Tickets not downloading or showing an old design

**Fix:** Generate tickets in **Settings → Tickets** and click **Regenerate All Tickets** in the Ticket Layout Editor
after changing the design, then retry the download from the Reservations view.

### I can't choose any event after login

**Cause:** Your user has no assigned events, or the event was archived.

**Fix:** Ask an admin to assign the event to you in **Management → Users**.

### Page shows "Access denied"

**Cause:** Your account role does not have permission for that page.

**Fix:** Log in with an ADMIN account, or ask an admin to adjust your role in **Users**.

### Cannot delete a table or seller

**Cause:** The item is linked to existing reservations.

**Fix:** Cancel all associated reservations before deleting.

### Seller says the portal link doesn't work

**Cause:** The access was revoked, the event was archived, or the seller has an old link from a copied event.

**Fix:** Open **Sellers**, click the key icon and set a password again, then send the link shown.

---

*For technical operations (Docker deployment, database backup/restore, SSL configuration), see the project's* `README.md` *and* `docs/` *folder.*

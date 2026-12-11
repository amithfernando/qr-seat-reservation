# Manual screenshots

Regenerate: start the app with a demo event, then run `pip install playwright && playwright install chromium && python docs/screenshots/capture_screenshots.py` (images go to `docs/images/screenshots/`).

The script is read-only and is not part of the Maven build. It expects an ACTIVE demo event (default name
`Riverside Charity Gala 2027`, override with `QR_EVENT`) with tables, sellers and reservations, and these
environment variables: `QR_TICKET_VALID` (a paid ticket that is not checked in), `QR_TICKET_CHECKED_IN`,
`QR_TICKET_UNPAID`, `QR_PORTAL_URL` + `QR_PORTAL_PASSWORD` (a seller portal link), optionally `QR_BASE_URL`,
`QR_ADMIN_USER`/`QR_ADMIN_PASSWORD`, `QR_RESERVATION_TEXT` (text of the reservation row to open) and
`QR_FAKE_CAMERA` (a `.y4m` video used as the camera feed for the check-in scanner, e.g. made with
`ffmpeg -loop 1 -i photo.png -t 2 -pix_fmt yuv420p cam.y4m`). Use fictional names only.

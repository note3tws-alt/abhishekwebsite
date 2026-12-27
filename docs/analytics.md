# Conversion tracking

Google Analytics 4 is already installed. The measurement ID is `GA_ID` in `build.py` (it is public by design, not a secret). No environment variables are needed. Events are sent by `track()` in `src/main.js`; every event carries `page_path`.

| Event | Fires when | Extra parameters |
|---|---|---|
| `cv_download` | A "Download CV" link is clicked | `link_text` |
| `career_enquiry_submit` | The career form was accepted by Netlify | |
| `freelance_enquiry_submit` | The business (project) form was accepted by Netlify | |
| `generate_lead` | Either form above, or a chat lead, was accepted | `method` |
| `whatsapp_click` | A WhatsApp link is clicked | `link_text` |
| `phone_click` | A phone link is clicked | |
| `email_click` | An email link is clicked | |
| `linkedin_click` | A LinkedIn link is clicked | `link_text` |
| `portfolio_view` | A case study page is opened | `project` |

Form events fire only after the server accepts the message, so a failed send is not counted. Names, emails and messages are never sent to Analytics.

## Set up once in GA4

1. Admin → Events: after the new version is live and each event has fired once, mark `cv_download`, `career_enquiry_submit`, `freelance_enquiry_submit` and `whatsapp_click` as key events. `generate_lead` overlaps with the two form events, so don't add them together.
2. Admin → Custom definitions: add event-scoped dimensions `project`, `link_text` and `method`.
3. Enhanced measurement may also log its own `file_download` for the CV. Use `cv_download` for reporting.

To check: Reports → Realtime, then click the links on the live site.

## Form emails

Both forms use Netlify Forms (`career-enquiry`, `freelance-enquiry`), like the chat form. Netlify emails submissions to the address set in Netlify → Forms → Notifications. The address is not in the code.

## Added 27 Dec 2026

- Every event carries `journey`: `business` or `hire`, the path the visitor is on. Register it as an event-scoped custom dimension in GA4 (Admin → Custom definitions) to compare the two.
- The forms' "Send on WhatsApp instead" button sends `whatsapp_click` with `link_text` set to "Send on WhatsApp instead".

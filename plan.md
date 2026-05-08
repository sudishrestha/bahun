# Bahun Baje — Project Plan

## 1. Overview

**Bahun Baje** is a platform that connects users with priests (Pandit, Bahun, Gurju, etc.) for booking religious ceremonies. The platform also includes an integrated e-commerce module for purchasing puja materials, managed combo offerings, and contextual classified ads tied to ceremony requirements.

## 2. Goals

- Enable priests to register, manage availability, set pricing, and publish ceremony requirements/procedures.
- Enable end-users to discover and book priests via multiple authentication methods.
- Provide an integrated e-commerce experience for puja materials, including admin-managed combos.
- Allow users to download ceremony requirements as a receipt and surface relevant product classified ads.
- Deliver a polished, culturally-resonant UI using the defined color palette.

## 3. User Roles

| Role          | Capabilities                                                                                          |
| ------------- | ----------------------------------------------------------------------------------------------------- |
| **Pandit / Bahun / Gurju** | Register, manage profile, manage calendar/availability, set hourly/category pricing, define ceremony requirements & procedures, accept/decline bookings, update booking status, provide feedback. |
| **User (Customer)** | Register via email, phone, Facebook, or Google. Search/book priests, view requirements, download receipts, buy puja materials, give feedback. |
| **Admin**     | Manage users, priests, categories, products, combos, classified ads, orders, and platform analytics via Odoo. |

## 4. Core Features

### 4.1 Priest Module
- Profile creation with identity verification.
- Calendar management for availability (day/time slots).
- Pricing configuration:
  - Per-hour rate.
  - Per-category rate (Bratabandha, Marriage, Puja, Shraddha, etc.).
- Ceremony management:
  - Select ceremony categories.
  - Define a requirement list (items needed).
  - Document procedure / steps.
- Booking management:
  - View booking requests with the user's mobile number for direct contact.
  - Update status (Requested → Accepted → In-Progress → Completed → Cancelled).
- Provide feedback after ceremony completion.

### 4.2 User Module
- Multi-channel registration (email, phone OTP, Facebook OAuth, Google OAuth).
- Search / filter priests by:
  - Category, price, location, rating, availability.
- Optional location-based discovery using **OpenStreetMap**.
- Book a priest → priest receives notification with user's mobile number.
- View booking history and update status from the user side.
- Provide feedback / ratings post-ceremony.
- Download requirement list as a printable receipt (PDF).
- Browse classified ads for relevant puja materials based on the requirement list.

### 4.3 Booking Flow
1. User searches priests by category and date.
2. User submits a booking request.
3. Priest receives notification (in-app + SMS/email) with user mobile number.
4. Priest accepts/declines; either party can directly contact via phone.
5. Status transitions tracked by both parties.
6. Post-ceremony feedback by both sides.

### 4.4 E-commerce Module
- Product catalog of puja materials.
- Admin-curated **Combo Packs** (e.g., "Bratabandha Combo", "Marriage Puja Combo").
- Cart, checkout, order tracking.
- Payment gateway integration (eSewa, Khalti, Stripe, etc. — to be finalized).
- Inventory management via Odoo.

### 4.5 Classified Ads Engine
- When a user views/downloads a ceremony requirement list, the system surfaces matching products from the e-commerce catalog as classified ads.
- Promotes admin combos when items overlap with the requirement list.

### 4.6 Notifications
- In-app, email, and SMS notifications for booking lifecycle events.
- Push notifications on mobile (future scope).

## 5. Tech Stack

| Layer            | Technology                                  |
| ---------------- | ------------------------------------------- |
| Admin Backend    | **Odoo** (ERP, product management, user management, orders, combos) |
| Frontend (Web)   | **React** (with Vite or Next.js)            |
| Database         | **PostgreSQL** (shared with Odoo where appropriate) |
| Maps / Geo       | **OpenStreetMap** (Leaflet / MapLibre)      |
| Auth             | Custom + OAuth providers (Google, Facebook), phone OTP |
| API Layer        | Odoo REST/JSON-RPC + custom Node/Python service if needed for mobile-first endpoints |
| Containerization | **Docker** + Docker Compose (one service per component) |
| Storage          | Object storage for images / PDFs (MinIO or S3-compatible) |
| Notifications    | SMTP (email), Twilio/Sparrow SMS (SMS)      |

## 6. Architecture (High-Level)

```
            ┌────────────────────────┐
            │      React Frontend     │
            │   (Users + Pandits)    │
            └───────────┬────────────┘
                        │ REST / JSON-RPC
                        ▼
            ┌────────────────────────┐
            │         Odoo            │
            │  - Admin UI             │
            │  - Products / Combos    │
            │  - Orders / Inventory   │
            │  - Custom Modules:      │
            │    Priests, Bookings,   │
            │    Categories, Reviews  │
            └───────────┬────────────┘
                        │
                        ▼
            ┌────────────────────────┐
            │      PostgreSQL         │
            └────────────────────────┘

  Side services (Dockerized):
   - OSM tile proxy / Nominatim (optional)
   - Notification worker (SMS/Email)
   - Object storage (MinIO)
```

## 7. Data Model (Initial Sketch)

- **users** (id, name, email, phone, auth_provider, role, created_at)
- **priests** (id, user_id, bio, verified, hourly_rate, location_lat, location_lng)
- **categories** (id, name, description) — e.g., Bratabandha, Marriage, Puja
- **priest_category_pricing** (priest_id, category_id, price)
- **availability** (priest_id, date, start_time, end_time, status)
- **ceremonies** (id, priest_id, category_id, procedure_text)
- **requirement_items** (id, ceremony_id, item_name, quantity, linked_product_id)
- **bookings** (id, user_id, priest_id, category_id, scheduled_at, status, user_phone)
- **feedback** (id, booking_id, by_user_id, rating, comment)
- **products** (id, name, price, stock, image_url)
- **combos** (id, name, price, product_ids[], category_id)
- **orders** / **order_items**
- **classified_ad_impressions** (user_id, product_id, source_requirement_id)

## 8. UI / Branding

### Color Palette — "Ceremony Contrast"
| Token              | Hex       | Usage                                                |
| ------------------ | --------- | ---------------------------------------------------- |
| Vermillion Red     | `#E31E24` | Celebration accents, high-priority alerts, Marriage tag |
| Incense Smoke      | `#E0E0E0` | Secondary buttons (Download Receipt, View Calendar)  |
| Copper Brown       | `#7B3F00` | Footer, admin borders                                |
| Ivory              | `#FFFFF0` | Alternate section backgrounds (e.g., Pandit dashboard)|
| Deep Saffron       | from logo | Primary action buttons                               |
| Temple Maroon      | from logo | Navigation bar                                       |
| Golden Ochre       | from logo | Navigation icons                                     |
| Marigold Orange    | from logo | E-commerce combo gradients                           |

### UI Guidelines
- **Primary Action Buttons:** Deep Saffron.
- **Navigation Bar:** Temple Maroon background, Golden Ochre icons.
- **E-commerce Combo Cards:** Linear gradient `Marigold Orange → Deep Saffron`.
- **Marriage / Bratabandha tags:** Vermillion Red badges.
- **Pandit Dashboard:** Ivory background for warmth/distinction.
- **Footer / Admin chrome:** Copper Brown.
- **Logo:** `logo.png` (in repo root).

## 9. Deployment

All services containerized with **Docker** and orchestrated via Docker Compose (Kubernetes optional later).

Suggested services:
- `odoo` — Odoo app server
- `postgres` — shared DB
- `frontend` — React app (served via Nginx)
- `nominatim` (optional) — self-hosted OSM geocoding
- `notifier` — worker for SMS/Email
- `minio` — object storage
- `nginx` — reverse proxy / TLS termination

## 10. Roadmap (Phased)

### Phase 1 — Foundation (Weeks 1–3)
- Repo setup, Docker Compose skeleton.
- Odoo base install + PostgreSQL.
- Custom Odoo modules: priests, categories, bookings.
- React app skeleton + auth (email/phone/Google/Facebook).

### Phase 2 — Booking MVP (Weeks 4–6)
- Priest profile, calendar, pricing.
- User search & booking flow.
- Notifications (email + SMS).
- Status transitions + feedback.

### Phase 3 — Ceremony Content (Weeks 7–8)
- Categories, requirement lists, procedure documentation.
- PDF receipt download.

### Phase 4 — E-commerce (Weeks 9–11)
- Product catalog + combos in Odoo.
- Cart, checkout, payment gateway.
- Order tracking.

### Phase 5 — Classified Ads & Polish (Weeks 12–13)
- Link requirement items → products → ads.
- UI polish, accessibility, performance.
- OpenStreetMap integration for nearby priest discovery.

### Phase 6 — Launch
- Staging → production deploy.
- Marketing site, onboarding for priests.

## 11. Open Questions

- Payment gateway preference (eSewa, Khalti, Stripe, others)?
- Languages supported at launch (Nepali / English / both)?
- Native mobile apps in scope, or PWA-first?
- Identity verification for priests — manual review or automated KYC?
- SMS provider for Nepal (Sparrow SMS, etc.)?

## 12. Repository Layout (Proposed)

```
/opt/bahun/
├── plan.md                  # this file
├── logo.png
├── docker-compose.yml
├── odoo/
│   ├── addons/
│   │   ├── bahun_priests/
│   │   ├── bahun_bookings/
│   │   ├── bahun_ceremonies/
│   │   └── bahun_combos/
│   └── config/
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
├── services/
│   └── notifier/
└── infra/
    ├── nginx/
    └── postgres/
```

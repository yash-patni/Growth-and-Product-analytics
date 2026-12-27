# Growth Analytics Taxonomy: SaaS Events → Last-Mile Logistics Mapping

To apply this analytics pipeline to an on-demand logistics marketplace (e.g., intra-city delivery), product events and core growth metrics map as follows:

| Pipeline Stage | Generic SaaS Event | Logistics / Marketplace Equivalent | Core Growth Metric |
| :--- | :--- | :--- | :--- |
| **Acquisition** | `signup` | `app_install` / `account_created` | New user signups by channel |
| **Intent** | `onboarding_started` | `fare_estimate_viewed` | Quote-to-booking intent rate |
| **Activation** | `first_project_created` | `booking_confirmed` | First-booking conversion rate |
| **Core Value** | `core_action_completed` | `trip_completed` | Completed orders per active user |
| **Retention** | `active_day_7` / `day_30` | `repeat_booking_d7` / `d30` | D7 / D30 shipper cohort retention |
| **Monetization** | `subscription_upgraded` | `business_plan_or_pass_purchased` | LTV, AOV, and take-rate impact |
| **Experimentation** | `variant_assigned` | `pricing_or_eta_prompt_variant` | Lift in completed bookings (z-test) |

## Key Business Questions Answered
1. **Funnel Drop-off:** Where do new users abandon between viewing a fare estimate and completing their first trip?
2. **Cohort Stickiness:** Which acquisition channels or user segments return for a repeat booking by Day 7 and Day 30?
3. **Churn Drivers:** Which early behavioral signals predict a shipper stopping after their first order?
4. **Experiment Readout:** Did the treatment variant produce a statistically significant lift in conversion without hurting guardrails?
# Business facts. Every price and fact here comes from the client's current
# website and booking forms (December 2026). Items marked CONFIRM are proposed
# defaults the owner must approve before launch.

import os
PREVIEW = os.environ.get("PREVIEW") == "1"
def tbc(q):
    """Preview-only tag marking text the owner still has to approve."""
    return f' <a class="tbc" href="questions.html#{q}">Needs your OK</a>' if PREVIEW else ""

SITE = "https://www.hassle-freeservicesny.com"
NAME = "Hassle-Free Services"
SLOGAN = "Make Your Stress, Our Stress."
EMAIL = "Hasslefree718@gmail.com"
PHONE = "(516) 814-9833"
PHONE_E164 = "+15168149833"
UPDATED = "December 5, 2026"
# Where the chat assistant sends call requests and messages (JSON POST). Empty = not connected yet.
# At launch: a Formspree/Make/Zapier webhook that emails the owner and adds the call to her calendar.
CHAT_ENDPOINT = ""

HOURS = [("Monday to Friday", "8:00 AM to 6:00 PM"), ("Saturday", "10:00 AM to 6:00 PM"), ("Sunday", "Closed")]

# (id, icon, name, price, unit/minimum, extra time, short description, includes, notes)
SERVICES = [
 dict(id="senior", icon="heart", name="Senior Errand & Companion",
      price=100, minimum="Includes up to 2 hours", extra="$50 per additional hour",
      blurb="Friendly companionship and errand help for older adults: grocery and pharmacy runs, post office and package errands, conversation and company.",
      includes=["Companionship, conversation, reading and games", "Grocery, pharmacy and post office errands", "Accompanying you to approved appointments and activities"],
      note="Non-medical only. No bathing, dressing, toileting, lifting, feeding or medication administration."),
 dict(id="pharmacy", icon="pill", name="Pharmacy Pickup & Delivery",
      price=45, minimum="1 hour minimum", extra="$20 per additional hour",
      blurb="We pick up prepared pharmacy orders and bring them to your door, sealed and unopened.",
      includes=["Pickup of orders that are ready at the pharmacy", "Delivery in the condition received", "Receipt for any amount paid"],
      note="You make sure the order is ready and give any authorization the pharmacy requires. Medication cost is billed separately."),
 dict(id="packages", icon="package", name="Package Pickup & Drop-Off",
      price=35, minimum="1 hour minimum", extra="$15 per additional hour",
      blurb="Returns and shipments taken off your hands: prepaid, packaged USPS, UPS, FedEx and Amazon returns and other approved shipments.",
      includes=["Pickup from your door", "Drop-off at the carrier or store", "Drop-off receipt sent to you"],
      note="Packages must be prepaid and properly packed. Extra fees may apply for long distances."),
 dict(id="grocery", icon="cart", name="Grocery & Personal Shopping",
      price=45, minimum="1 hour minimum", extra="$15 per additional hour",
      blurb="Send us your list. We shop, check with you before any big substitution, and deliver.",
      includes=["Shopping from your list", "A call or text before major substitutions", "Itemized receipt with every delivery"],
      note="The cost of groceries and items is billed separately, at cost."),
 dict(id="laundry", icon="shirt", name="Laundry Pickup & Drop-Off",
      price=40, minimum="1 hour minimum", extra="$15 per additional hour",
      blurb="We take your laundry to the laundromat or dry cleaner and bring it back when it's done.",
      includes=["Pickup and return", "Your care instructions passed on", "Receipt for laundromat charges"],
      note="Laundromat and dry-cleaning charges are separate from our fee."),
 dict(id="home-cleaning", icon="home", name="Residential House Cleaning",
      price=175, minimum="2 hour minimum", extra="$75 per additional hour",
      blurb="Light housekeeping for your home: kitchens, bathrooms, floors, dusting and trash.",
      includes=["Sweeping, mopping and vacuuming", "Kitchen and bathroom surfaces", "Dusting and taking out household trash"],
      note="Final price depends on the size and condition of the home and the services requested. We confirm it before we start."),
 dict(id="office-cleaning", icon="building", name="Commercial & After-Hours Cleaning",
      price=350, minimum="2 hour minimum", extra="$175 per additional hour",
      blurb="After-hours cleaning for offices and other approved commercial spaces.",
      includes=["Scheduled after closing time", "Work areas, kitchens and restrooms", "One-time or recurring"],
      note="Final price depends on the size of the space, frequency and services requested. We confirm it before we start."),
]

# Package Hub plans (from the client's enrollment form)
PLANS = [
 dict(id="basic", name="HFS Basic", price=10, limit="Up to 5 standard packages a month"),
 dict(id="plus", name="HFS Plus", price=15, limit="Up to 15 standard packages a month"),
 dict(id="premium", name="HFS Premium", price=25, limit="Up to 25 standard packages a month"),
 dict(id="business", name="HFS Business", price=45, limit="High-volume business receiving. Package limits agreed with you."),
]

# CONFIRM: proposed Package Hub rules (not on the current site)
HOLD_DAYS = 14          # free holding period per package
ABANDON_DAYS = 30       # after this, package treated as abandoned / returned to sender
PACKAGE_LIABILITY = 100 # default liability per package unless higher value declared in advance

# Hair care service is back on the site (pending the owner's answer to question 1).
SERVICES.append(dict(id="hair", icon="scissors", name="Hair Care Treatment & Wash",
      price=25, minimum="Booking fee", extra="Treatment price confirmed when we book you in",
      blurb="In-home hair care treatment and wash, by appointment.",
      includes=["Treatment and wash in your home", "Appointment time that suits you", "Price confirmed before your visit"],
      note="The $25 booking fee secures your appointment and is non-refundable, as set out in our cancellation policy."))

# Questions to confirm with the owner before launch. Each one shows up as a
# "Needs your OK" tag on the preview site, linked to this list.
QUESTIONS = [
 ("q1", "Hair care license", "The site lists in-home Hair Care Treatment & Wash. In New York, doing hair for pay usually needs a state appearance-enhancement (cosmetology) or natural-hair-styling license.",
  "Is the person who does hair licensed in New York? If yes, may we show the license number? If not, should we take the service off until they are?"),
 ("q2", "Extra time is charged per hour", "Your booking form says things like \"Additional time: $15\". The site says \"$15 per additional hour\" (and the same for every service).",
  "Is each extra-time price per additional hour? If not, what unit is it (per 30 minutes, flat fee)?"),
 ("q3", "Commercial cleaning extra time", "The site says commercial cleaning is $350 for the first 2 hours, then $175 per additional hour.",
  "Is $175 per additional hour correct?"),
 ("q4", "Package holding period", "The site says packages are held free for up to 14 days.",
  "How many days do you want to hold packages for free?"),
 ("q5", "Unclaimed packages", "The site says that if a package isn't collected within 30 days, it may be returned to the sender or disposed of as the law allows.",
  "Is 30 days right, and is that what you want to happen to unclaimed packages?"),
 ("q6", "Liability for lost or damaged packages", "The site says your liability is limited to $100 per package unless the customer declares a higher value in advance and you agree.",
  "What maximum amount are you comfortable covering per package? Do you have business insurance that covers packages?"),
 ("q7", "Items you won't accept", "The site lists items the Package Hub won't accept: perishable food or flowers, live animals or plants, cash or gift cards, weapons, hazardous materials, illegal items, anything needing refrigeration, and oversized items unless agreed.",
  "Is this list right? Anything to add or remove?"),
 ("q8", "Going over the package limit", "The site says that if a member goes over their monthly limit, you'll contact them to upgrade or agree a per-package fee first.",
  "Is that how you want to handle it? Do you want to set a per-package fee?"),
 ("q9", "Late cancellation fee", "Your agreement mentions a fee for cancelling with less than 24 hours' notice but no amount. The site says the fee is up to the minimum charge for the booked service.",
  "What should the late cancellation fee be?"),
 ("q10", "Complaints and refunds", "The site asks customers to report problems within 48 hours, and says you'll redo the work or give a credit or refund for the affected part.",
  "Is 48 hours OK, and is that your refund approach?"),
 ("q11", "Partial-month membership refunds", "The site says membership fees already paid aren't refunded for partial months, and the plan stays active until the end of the paid month.",
  "Is that OK?"),
 ("q12", "Reply time", "The site promises a reply to messages within one business day.",
  "Can you keep that promise?"),
 ("q13", "Membership notices", "The site promises a cancellation confirmation email within one business day and an email at least 30 days before any price change.",
  "Can you keep those promises? (The 30-day notice protects you under New York's auto-renewal law.)"),
 ("q14", "How long you keep records", "The Privacy Policy says: booking and payment records kept up to 7 years, package records 1 year after pickup, messages from non-clients deleted within 12 months, door codes deleted when service ends.",
  "Does that match what you do, or what you're willing to do?"),
 ("q15", "Security practices", "The Privacy Policy says you use two-step sign-in where available, limit team access to what each person needs, store keys securely, and use a payment processor for cards.",
  "Is all of that true today? If not, which parts should we change?"),
 ("q16", "Business name and address", "The site shows \"Hassle-Free Services\", your email and phone, but no mailing address or registered business name (LLC etc.).",
  "What's your registered business name, and is there a mailing address you're happy to show?"),
 ("q17", "Service area", "The site says you serve clients in New York and confirm each address before booking.",
  "Which areas do you cover (for example, specific boroughs or Long Island towns)? Listing them helps you show up on Google."),
 ("q18", "How customers pay", "The site says nothing is charged when a booking is requested, and that you send a secure payment link after confirming. Memberships are paid on a secure checkout page.",
  "Is that how you'd like payment to work? Do you already use Stripe, Square or another processor?"),
 ("q19", "Text messages", "The site offers customers a tick-box to receive texts about bookings and deliveries, and says \"call or text\" (516) 814-9833.",
  "Do you text customers from that number? Are you OK only texting people who tick the box?"),
 ("q20", "Package pickup with ID", "The site says packages are released during opening hours to the member, or someone they name in writing, after checking photo ID. You look at the ID but don't copy it.",
  "Is that how pickup works? Can members pick up outside opening hours?"),
 ("q21", "Hair care booking fee", "The site says the $25 hair care booking fee is non-refundable and the treatment price is confirmed when the appointment is booked.",
  "Is that right? What do hair treatments usually cost, so we can show a starting price?"),
 ("q22", "Chat assistant and call booking", "The site now has a chat assistant (bottom right). It answers questions using only the prices and policies on this site, and lets visitors request a phone call (day and time within your opening hours, 30-minute slots) or leave a message. It promises a confirmation email.",
  "Are you happy with the chat? Which email should call requests go to? Should calls be booked straight into a calendar (Google Calendar, Calendly), or do you want to confirm each one yourself? Which hours can you take calls?"),
]

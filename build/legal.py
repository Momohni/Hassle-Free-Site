"""Legal pages: Privacy Policy, Terms of Service (incl. Client Service Agreement),
Package Hub Membership Terms, Accessibility Statement.
Drafted for a small New York errand/cleaning/package business. Recommend a
New York attorney review before launch."""
from data import *

def toc(items):
    return '<ul class="toc">' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items) + "</ul>"

def wrap(title, intro, sections):
    return f'''<section class="band"><div class="wrap doc">
<h1>{title}</h1>
<p class="updated">Last updated: {UPDATED}</p>
{intro}
{toc([(i, t) for i, t, _ in sections])}
{"".join(f'<h2 id="{i}">{t}</h2>{b}' for i, t, b in sections)}
</div></section>'''

CONTACT = f"<p>{NAME}<br>Email: <a href=\"mailto:{EMAIL}\">{EMAIL}</a><br>Phone: {PHONE}</p>"

def privacy():
    s = [
     ("collect", "Information we collect", f'''
<p>We collect only what we need to provide and arrange our services:</p>
<ul>
<li><strong>Contact details</strong>: your name, email address and phone number.</li>
<li><strong>Service details</strong>: your service or billing address, the service you request, dates and times, and the instructions you give us, such as shopping lists, building access instructions, keys, door or lockbox codes, and information about pets or hazards.</li>
<li><strong>Package Hub details</strong>: the packages we receive for you (carrier, tracking number, sender name as shown on the label, arrival and pickup dates) and the photo ID details we check at pickup. We look at your ID to confirm who you are. We don't photocopy or keep a copy of it.{tbc('q20')}</li>
<li><strong>Payment details</strong>: payments are handled by our payment processor. We receive confirmation of payment and limited card details (such as card type and last four digits). We never see or store your full card number.</li>
<li><strong>Messages</strong>: emails, texts and calls you exchange with us.</li>
<li><strong>Chat assistant</strong>: if you use the chat on our website to request a call or send a message, we receive your name, email, phone number (for calls), preferred call time and what you type. The chat is automated and answers from the information on this website. It doesn't use cookies or tracking, and we don't use what you type for anything except replying to you.</li>
<li><strong>Basic technical data</strong>: like any website, our hosting provider records standard server logs (such as IP address, browser type and pages visited) to keep the site secure and working.</li>
</ul>
<p>Please don't send us medical records, Social Security numbers, bank details or card PINs. We don't need them.</p>'''),
     ("use", "How we use it", '''
<ul>
<li>To answer your questions, schedule and carry out your bookings, and receive and release your packages.</li>
<li>To send booking confirmations, arrival notices, receipts, renewal notices and other service messages.</li>
<li>To take payment and keep business and tax records.</li>
<li>To keep our clients, team and property safe, and to prevent fraud.</li>
<li>To meet our legal obligations.</li>
</ul>
<p>We don't sell your personal information, and we don't share it for targeted advertising.</p>'''),
     ("share", "Who we share it with", f'''
<p>We share information only as needed to run our business:</p>
<ul>
<li><strong>Our team members</strong> who carry out your booking, and only the details they need for it.</li>
<li><strong>Service providers</strong> that work for us under confidentiality obligations: our website host, online form provider, payment processor, and email and text-messaging providers.</li>
<li><strong>Pharmacies, stores, carriers and laundromats</strong>, only as needed to complete the task you asked for (for example, giving your name to collect a prepared prescription).</li>
<li><strong>Authorities or others</strong> when the law requires it, or when needed to protect someone's health or safety in an emergency.</li>
</ul>'''),
     ("sms", "Text messages", '''
<p>We send text messages only if you've agreed to receive them, for example by ticking the text-message box on one of our forms. Texts are about your bookings, deliveries and account. Message frequency varies, and message and data rates may apply. Reply <strong>STOP</strong> to stop receiving texts or <strong>HELP</strong> for help. Agreeing to texts is never a condition of buying from us.</p>
<p>We don't sell or share your mobile number or text-message consent with anyone for their own marketing.</p>'''),
     ("cookies", "Cookies and tracking", '''
<p>This website doesn't use advertising cookies, analytics trackers, social media pixels or session-recording tools, and its fonts are hosted on our own site rather than loaded from third parties. Our hosting or form providers may set strictly necessary cookies that keep forms and security features working.</p>
<p>Because we don't track you across websites, we don't change how we handle your information when your browser sends a "Do Not Track" or Global Privacy Control signal. There is nothing to opt out of.</p>
<p>If we ever add analytics or advertising tools, we'll update this policy first and ask for your consent where the law requires it.</p>'''),
     ("keep", "How long we keep it", f'''
<p>We keep booking, payment and membership records for as long as you're a client and then for up to seven years for tax and legal reasons. Package records are kept for one year after pickup. Keys are returned, and door or lockbox codes are deleted, when your booking or service relationship ends. Messages from people who don't become clients are deleted within 12 months.{tbc('q14')}</p>'''),
     ("security", "How we protect it", f'''
<p>We use reasonable administrative, technical and physical safeguards suited to a small business, including password-protected accounts with two-step sign-in where available, limiting each team member's access to what they need, secure storage of keys, and payment processing by a provider that meets card-industry security standards. {tbc('q15')} No system is perfectly secure. If a security breach affects your information, we'll notify you as the law requires, including under New York's SHIELD Act.</p>'''),
     ("rights", "Your choices and rights", f'''
<p>You can ask us to tell you what personal information we have about you, correct it, or delete it (unless we must keep it by law), and you can opt out of text messages or non-essential emails at any time. To make a request, email <a href="mailto:{EMAIL}">{EMAIL}</a> or call {PHONE}. We'll respond within 30 days and may need to confirm your identity first. We won't treat you differently for using these rights.</p>
<p><strong>California residents</strong>: under the California Online Privacy Protection Act, this policy describes what we collect, who we share it with and how you can review or request changes to your information. We don't sell or share personal information as those terms are defined under California law.</p>'''),
     ("children", "Children", '''
<p>Our website and services are for adults. We don't knowingly collect personal information from children under 13. If you believe a child has sent us information, contact us and we'll delete it.</p>'''),
     ("changes", "Changes to this policy", '''
<p>If we change this policy, we'll post the new version here with a new "last updated" date. If a change is significant, we'll also tell clients by email before it takes effect.</p>'''),
     ("contact", "Contact us", CONTACT),
    ]
    intro = f"<p>This Privacy Policy explains how {NAME} (\"we\", \"us\") collects, uses and protects personal information when you use our website, book a service or join the Package Hub.</p>"
    return wrap("Privacy Policy", intro, s)

def terms():
    s = [
     ("about", "About these terms", f'''
<p>These Terms of Service apply when you use this website or book a service from {NAME}. When you book, they form part of your Client Service Agreement with us, which you'll receive and sign when your booking is confirmed. Package Hub memberships are also covered by our <a href="membership-terms.html">Membership Terms</a>. If these documents conflict, the Client Service Agreement you signed applies, then the Membership Terms, then these terms.</p>'''),
     ("services", "Our services", '''
<p>We provide non-medical convenience and companion services, such as errands, pickups and deliveries, grocery and personal shopping, laundry pickup and drop-off, residential and commercial cleaning, and non-medical companionship. We perform only the services you request and we accept. Extra tasks may need extra time, fees and our approval.</p>'''),
     ("limits", "Non-medical services only", '''
<p>We are not a home health agency, nursing service, home care agency or medical provider. We don't provide hands-on personal or medical care, including bathing, dressing, toileting, lifting or transferring, feeding, giving or organizing medication, wound care, injections, medical assessments or nursing services. We don't make medical decisions or give medical advice. In an emergency, our team may call 911 and your emergency contact. We are not a substitute for emergency, medical or licensed home care services.</p>'''),
     ("booking", "Booking, prices and payment", '''
<ul>
<li>Requesting a booking online doesn't create a contract or charge you. A booking is confirmed when we confirm it with you in writing.</li>
<li>Prices on our website are starting prices for our service fee. We confirm your total before work begins. Cleaning prices depend on the size and condition of the space and the services requested.</li>
<li>Additional time, or additional services you ask for, may be charged at the rates shown on our website. We'll get your approval first whenever reasonably possible.</li>
<li>Anything we buy on your behalf (groceries, pharmacy items, postage, laundry charges and similar) is billed separately at cost. You'll get the receipt and any change.</li>
<li>Payment is made through our secure payment link or another method we agree with you. Our team will never ask for your PIN, online banking password or card number, and won't use your card without a separate written authorization.</li>
</ul>'''),
     ("cancel", "Cancelling or rescheduling", f'''
<ul>
<li>Please give at least 24 hours' notice to cancel or reschedule.</li>
<li>Cancellations with less than 24 hours' notice may carry a cancellation fee of up to the minimum charge for the booked service.{tbc('q9')} If a team member has already arrived or started work, you may be charged for all or part of the scheduled service.</li>
<li>We may cancel or reschedule because of emergencies, unsafe conditions, severe weather or staff availability. If we cancel, you won't be charged for that booking.</li>
</ul>'''),
     ("refunds", "Problems and refunds", f'''
<p>If something isn't right, tell us within 48 hours by email or phone so we can look into it. Where we didn't provide a service as agreed, we'll redo it, or give a credit or refund for the affected part, depending on the circumstances.{tbc('q10')} Fees for purchases made on your behalf follow the store's own return policy.</p>'''),
     ("property", "Your property, keys and access", '''
<ul>
<li>We take reasonable care with your home, belongings, packages, groceries and laundry. Please tell us in advance about anything fragile, valuable or needing special care, and don't leave cash, jewelry, ID or medication in laundry bags.</li>
<li>We aren't responsible for pre-existing damage, normal wear and tear, manufacturer defects, damage caused by inaccurate instructions, or damage caused by a third-party laundromat or dry cleaner.</li>
<li>Keys, door codes and access information are used only to perform your booking and are never shared with anyone who isn't authorized. You confirm you're allowed to give us access to the location.</li>
<li>Please tell us about hazards, aggressive animals or building restrictions. Our team may stop or leave a job that becomes unsafe.</li>
</ul>'''),
     ("conduct", "Respect for our team", '''
<p>Harassment, threats, discrimination or abusive behavior toward our team may lead to immediate termination of service. Tips are always optional. Our team members may not borrow or lend money, accept significant gifts, or take on financial or legal roles for clients.</p>'''),
     ("liability", "Limitation of liability", '''
<p>We'll use reasonable care in everything we do. To the extent the law allows, we aren't liable for indirect, incidental or consequential losses, or for delays caused by traffic, weather, stores, pharmacies, carriers or other things outside our reasonable control. Nothing in these terms limits any rights you have that the law doesn't allow us to limit, or our liability for our own negligence where the law doesn't allow it to be limited.</p>'''),
     ("website", "Using this website", '''
<p>You may use this website to learn about our services and to contact or book with us. Please don't misuse it, interfere with its security or submit false information. The content, logo and images on this site belong to Hassle-Free Services or are used with permission.</p>'''),
     ("law", "Governing law and changes", '''
<p>These terms are governed by the laws of the State of New York. We may update these terms. The version posted on this page when you book applies to that booking. If any part of these terms is found unenforceable, the rest still applies.</p>'''),
     ("contact", "Contact us", CONTACT),
    ]
    return wrap("Terms of Service", f"<p>Please read these terms before booking. They're written to be plain and clear. If anything is unclear, ask us.</p>", s)

def membership():
    plans = "".join(f"<li><strong>{p['name']}</strong>: ${p['price']} per month. {p['limit']}</li>" for p in PLANS)
    s = [
     ("plans", "Plans and what's included", f'''
<p>A Package Hub membership lets you have packages delivered to our receiving location. We receive them, notify you, and hold them for pickup. Your Package Hub address is sent in your welcome email.</p>
<ul>{plans}</ul>
<p>Package limits are per calendar month. If you go over your plan's limit, we'll contact you to move you to a larger plan or agree a per-package fee before charging anything extra.{tbc('q8')}</p>'''),
     ("renewal", "Automatic renewal", f'''
<ul>
<li><strong>Your membership renews automatically every month</strong> and you'll be charged your plan's monthly price, plus any applicable sales tax, until you cancel.</li>
<li>You're charged when you join and then on the same day each month, to the card you gave at checkout.</li>
<li>There's no minimum term and no cancellation fee.</li>
<li>When you join, we'll email you these terms, your plan, its price and how to cancel.</li>
<li>We'll email you at least 30 days before any change to your price or these terms. If you don't want to continue, you can cancel before the change takes effect.{tbc('q13')}</li>
</ul>'''),
     ("cancel", "How to cancel", f'''
<p>You can cancel at any time, using whichever of these is easiest for you:</p>
<ul>
<li>Online, on our <a href="cancel.html">Cancel Membership page</a></li>
<li>By email to <a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>By phone at {PHONE} during opening hours</li>
</ul>
<p>Cancellation takes effect at the end of the monthly period you've already paid for, and you won't be charged again. We'll email you a confirmation within one business day. Monthly fees already paid aren't refunded for partial months, unless the law requires it or we failed to provide the service.{tbc('q11')}</p>'''),
     ("packages", "Accepted packages", f'''
<p>A standard package is a box, bag or envelope one person can lift and carry safely. Please don't ship, and we won't accept: perishable food or flowers, live animals or plants, cash or gift cards, firearms, ammunition or weapons, hazardous or flammable materials, illegal items, or anything requiring refrigeration. Oversized or unusually heavy items need our agreement in advance. We may refuse a delivery that appears damaged, leaking or unsafe.{tbc('q7')}</p>'''),
     ("holding", "Holding, pickup and unclaimed packages", f'''
<ul>
<li>We hold each package for up to {HOLD_DAYS} days from arrival at no extra cost.{tbc('q4')}</li>
<li>Packages are released during opening hours to you, or to someone you've named in writing, after we check photo ID that matches the name on the package or your membership.{tbc('q20')}</li>
<li>If a package hasn't been collected after {HOLD_DAYS} days, we'll contact you. If it still isn't collected within {ABANDON_DAYS} days of arrival, we may return it to the sender where possible, or otherwise dispose of it as the law allows.{tbc('q5')}</li>
<li>When your membership ends, please collect any remaining packages within {HOLD_DAYS} days.</li>
</ul>'''),
     ("liability", "Lost or damaged packages", f'''
<p>We take reasonable care of every package in our hands. We aren't responsible for a package's contents, for damage that happened before we received it, or for items a carrier never delivered to us. If a package is lost or damaged while in our care, our responsibility is limited to ${PACKAGE_LIABILITY} per package, unless you told us in writing of a higher value before it arrived and we agreed to accept it.{tbc('q6')} This doesn't limit any rights the law gives you that can't be limited.</p>'''),
     ("privacy", "Your information", '''
<p>We use your details and package information only to run your membership, as described in our <a href="privacy.html">Privacy Policy</a>.</p>'''),
     ("contact", "Contact us", CONTACT),
    ]
    return wrap("Package Hub Membership Terms", "<p>These terms apply to Hassle-Free Package Hub memberships, together with our <a href=\"terms.html\">Terms of Service</a>.</p>", s)

def accessibility():
    s = [
     ("goal", "Our goal", '''
<p>We want everyone, including people with disabilities and older adults, to be able to use this website easily. We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.1, level AA.</p>'''),
     ("done", "What we've done", '''
<ul>
<li>Text and buttons have strong color contrast and readable sizes, and the page can be zoomed to 200% without losing content.</li>
<li>Every meaningful image has a text description (alt text).</li>
<li>The whole site, including every form, works with a keyboard alone, with a visible focus outline.</li>
<li>Form fields have visible labels, required fields are marked, and errors are explained in words next to the field.</li>
<li>Pages use proper headings and landmarks for screen readers, and there's a "skip to main content" link.</li>
<li>Motion is kept to a minimum and respects your device's reduced-motion setting.</li>
</ul>'''),
     ("help", "Need help or found a problem?", f'''
<p>If something on this site is hard to use, please tell us. We'll fix it and, in the meantime, help you by phone or email, including taking your booking for you.</p>
{CONTACT}
<p>We aim to reply within two business days.</p>'''),
    ]
    return wrap("Accessibility Statement", "", s)

def build(page, write):
    write("privacy.html", page("privacy.html", "Privacy Policy | Hassle-Free Services", "How Hassle-Free Services collects, uses and protects your personal information.", privacy()))
    write("terms.html", page("terms.html", "Terms of Service | Hassle-Free Services", "The terms for using the Hassle-Free Services website and booking our services.", terms()))
    write("membership-terms.html", page("membership-terms.html", "Package Hub Membership Terms | Hassle-Free Services", "Terms for Hassle-Free Package Hub memberships, including automatic renewal, cancellation and package rules.", membership()))
    write("accessibility.html", page("accessibility.html", "Accessibility Statement | Hassle-Free Services", "How Hassle-Free Services makes its website accessible to everyone, including older adults and people with disabilities, and how to get help.", accessibility()))

#!/usr/bin/env python3
"""Generates the GTAC Financial Transformation static page."""

with open("pricing_widget_body.html", encoding="utf-8") as f:
    PRICING_WIDGET_HTML = f.read()

YOUTUBE_ID = "LWJBZmVwbxM"

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Your Financial Transformation Is Our Promise! | GTAC</title>
    <meta name="description" content="The most powerful financial literacy membership in America — backed by FREE credit repair & credit-building support from the GTAC Foundation.">
    <link rel="icon" href="assets/images/stars-badge.png">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="assets/css/style.css">
    <link rel="stylesheet" href="assets/css/pricing-widget.css">
</head>
<body>
"""

FOOT = """<script src="assets/js/main.js"></script>
</body>
</html>
"""


def build():
    body = f"""    <div class="top-bar"></div>

    <section class="teal-hero">
        <div class="container teal-hero-top reveal">
            <img src="assets/images/stars-badge.png" alt="GTAC — Great Times Are Coming Financial" class="teal-logo">
            <a href="#packages" class="pill-btn-dark">Credit Improvement Opportunity</a>
        </div>
        <div class="container teal-hero-headlines reveal">
            <h1>Financial Literacy First</h1>
            <h1>Credit Rebuilding Second</h1>
            <h2>(Complimentary Foundation Support)</h2>
            <h2 class="light">6-Month Satisfaction Guarantee</h2>
        </div>
    </section>

    <section class="section" style="padding-bottom:30px;">
        <div class="container" style="text-align:center;">
            <h2 class="reveal" style="font-size:2.2rem;margin-bottom:30px;">Your Financial Transformation Is Our Promise!</h2>

            <div class="video-wrap reveal">
                <iframe src="https://www.youtube.com/embed/{YOUTUBE_ID}" title="GTAC Financial Transformation" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
            </div>

            <p class="lead reveal" style="margin-top:30px;color:var(--teal-dark);font-weight:600;">Master Your Money. Strengthen Your Credit. Transform Your Future.</p>
            <h3 class="reveal" style="font-size:1.4rem;margin:14px auto;">Your Financial Transformation Is Our Promise!</h3>

            <div class="hero-body reveal">
                <p>The most powerful financial literacy membership in America — backed by <b>FREE credit repair &amp; credit-building support from the GTAC Foundation.</b></p>
                <p>You get the <b>education</b>, <b>roadmaps</b>, and <b>hands-on support</b> to take control of your <b>financial life</b>… and while you learn, <b>our nonprofit Foundation works behind the scenes to help repair, rebuild, and enhance your credit profile at no extra cost.</b></p>
            </div>
            <p class="reveal" style="text-align:center;font-weight:700;margin-top:18px;">CTA: Start Your Financial Transformation</p>
        </div>
    </section>

    <section class="teal-band reveal">
        <div class="container">
            <h2>Credit Improvement Opportunity</h2>
        </div>
    </section>

    <section class="section alt" style="padding-top:0;margin-top:-70px;">
        <div class="container">
            <div class="eligibility-card reveal">
                <img src="assets/images/img-phone-selfie.png" alt="Excited GTAC member">
                <h2 class="section-title" style="font-size:1.8rem;">Free Financial Education – Limited to 10 People</h2>
                <p class="section-subtitle">GTAC is offering a limited credit improvement opportunity through a financial education–based program, available to 10 selected participants only.</p>
                <p class="section-subtitle" style="margin-top:14px;">This opportunity is designed for individuals who want to improve their credit readiness in preparation for buying a car or a home, using structured education, guidance, and financial tools.</p>

                <h3 style="font-size:1.05rem;margin-top:26px;margin-bottom:8px;">Eligibility Requirements</h3>
                <ul>
                    <li>To qualify, participants must be subscribed to one of GTAC's active plans.</li>
                    <li>This allows full access to our educational resources and support systems.</li>
                </ul>

                <div class="disclosure-box">
                    <strong>Important Disclosure</strong>
                    <ul style="margin-top:10px;">
                        <li>This is a financial education program, not a direct credit repair service.</li>
                        <li>No specific credit score increase is guaranteed.</li>
                        <li>Spots are strictly limited to 10 participants.</li>
                    </ul>
                </div>

                <div style="text-align:center;margin-top:26px;">
                    <a href="#packages" class="btn btn-primary" style="background:var(--navy);width:100%;justify-content:center;">Browse Our Packages</a>
                </div>
            </div>

            <div class="checklist-row reveal">
                <ul>
                    <li>Financial Literacy First</li>
                    <li>Complimentary Credit Enhancement</li>
                    <li>Nonprofit Foundation Support</li>
                    <li>6-Month Satisfaction Guarantee</li>
                </ul>
                <img src="assets/images/stars-badge.png" alt="GTAC">
            </div>
        </div>
    </section>

    <section class="section">
        <div class="container">
            <div class="section-header center">
                <div class="section-tag">The GTAC Advantage</div>
                <h2 class="section-title">You Learn. We Support. You Transform</h2>
                <p class="section-subtitle">GTAC gives you a complete system that combines financial education, personalized planning, and free credit support from our nonprofit — all working together to help you change your financial life for good.</p>
            </div>

            <div class="advantage-item reveal">
                <div class="advantage-text">
                    <div class="advantage-num">1</div>
                    <h3>You Get the Financial Education You Never Received</h3>
                    <p>Simple, step-by-step tools that teach you:</p>
                    <ul>
                        <li>How credit actually works</li>
                        <li>How lenders evaluate applicants</li>
                        <li>How to prepare for major milestones</li>
                        <li>How to protect and grow your financial health</li>
                    </ul>
                    <p>We make financial literacy easy to understand and easy to apply.</p>
                </div>
                <div class="advantage-media"><img src="assets/images/img-phone-selfie.png" alt="Financial education"></div>
            </div>

            <div class="advantage-item reveal">
                <div class="advantage-text">
                    <div class="advantage-num">2</div>
                    <h3>You Get a Customized Accelerator Readiness Roadmap</h3>
                    <p>Instead of guessing what to do next, you get a personalized, high-speed plan tailored for:</p>
                    <ul>
                        <li>Car loan readiness</li>
                        <li>Mortgage readiness</li>
                        <li>Business funding readiness</li>
                    </ul>
                    <p>No one-size-fits-all timeline. Just the fastest, most effective path based on your financial profile.</p>
                </div>
                <div class="advantage-media"><img src="assets/images/img-roadmap-mountain.jpg" alt="Your readiness roadmap"></div>
            </div>

            <div class="advantage-item reveal">
                <div class="advantage-text">
                    <div class="advantage-num">3</div>
                    <h3>The GTAC Foundation Works Behind the Scenes — For Free</h3>
                    <p>While you learn, our nonprofit Foundation provides complimentary credit support, including:</p>
                    <ul>
                        <li>Credit profile reviews</li>
                        <li>Dispute assistance</li>
                        <li>Credit-building strategies</li>
                        <li>Monthly guidance &amp; enhancement support</li>
                    </ul>
                    <p class="highlight">Support that many companies charge thousands for, you get free as a GTAC member.</p>
                </div>
                <div class="advantage-media"><img src="assets/images/img-credit-score.jpg" alt="Excellent credit score"></div>
            </div>

            <div class="advantage-full reveal">
                <div class="advantage-num">4</div>
                <h3 style="text-align:center;">You're Not Doing This Alone</h3>
                <p class="section-subtitle" style="text-align:center;margin:0 auto 24px;">Most people struggle because they lack a plan, guidance, support, and accountability.</p>
                <div class="compare-grid">
                    <div class="compare-box compare-bad">
                        <h4>Most People Struggle Because They Lack</h4>
                        <ul>
                            <li>A plan</li>
                            <li>Guidance</li>
                            <li>Support</li>
                            <li>Accountability</li>
                        </ul>
                    </div>
                    <div class="compare-box compare-good">
                        <h4>At GTAC, You Get</h4>
                        <ul>
                            <li>A roadmap</li>
                            <li>A support team</li>
                            <li>A member community</li>
                            <li>A nonprofit foundation helping you behind the scenes</li>
                        </ul>
                    </div>
                </div>
                <p style="text-align:center;margin-top:20px;font-weight:700;">You get the complete system you always needed.</p>
            </div>

            <div class="advantage-item reveal" style="margin-bottom:40px;">
                <div class="advantage-text">
                    <div class="advantage-num">5</div>
                    <h3>Your Transformation Is Protected</h3>
                    <p>We believe in your progress so strongly that we offer the industry's most powerful promise:</p>
                    <p class="highlight" style="margin-top:10px;">If after 6 months you're not satisfied with your financial clarity, confidence, and progress — we refund you AND keep helping you for free for another 6 months.</p>
                    <p style="margin-top:10px;">No one else offers this! Because no one else can stand behind their system like GTAC!</p>
                </div>
                <div class="advantage-media"><img src="assets/images/img-handshake-gtac.jpg" alt="Protected transformation"></div>
            </div>

            <div class="oneliner-box reveal">
                <div class="section-tag" style="color:var(--teal);">The GTAC Advantage — In One Line</div>
                <p style="font-size:1.15rem;">Education. A tailored roadmap. A support team. Free foundation assistance. And a promise backed by a 6-month guarantee, for total FINANCIAL TRANSFORMATION.</p>
            </div>
        </div>
    </section>

    <section id="packages">
        <div class="container">
            <div class="section-header center">
                <div class="section-tag">Our Packages</div>
                <h2 class="section-title">Browse Our Packages</h2>
            </div>
            <p class="promo-banner reveal">"Start Your Journey Today - 50% OFF Limited Promotion"</p>
{PRICING_WIDGET_HTML}
        </div>
    </section>

    <section class="section">
        <div class="container">
            <div class="guarantee-wrapper">
                <div class="founder-photo reveal">
                    <img src="assets/images/img-founder-abdul.png" alt="Abdul, GTAC Founder">
                </div>
                <div class="reveal">
                    <div class="section-tag">The GTAC Leap of Faith Guarantee</div>
                    <h2 class="section-title">Your Financial Transformation Is Our Promise — And We Stand Behind It Fully</h2>
                    <p class="section-subtitle">If after 6 full months, you've completed your roadmap steps, and you are not satisfied with your financial clarity, confidence, or progress:</p>
                    <div class="guarantee-steps">
                        <div class="guarantee-step">
                            <div class="guarantee-num">1</div>
                            <p>We refund 100% of your membership payments.</p>
                        </div>
                        <div class="guarantee-step">
                            <div class="guarantee-num">2</div>
                            <p>And the GTAC Foundation continues to help you FREE for another 6 months.</p>
                        </div>
                    </div>
                    <p style="font-weight:700;">This is our leap of faith in your transformation.</p>
                </div>
            </div>
        </div>
    </section>

    <section class="section alt">
        <div class="container">
            <div class="section-header center">
                <div class="section-tag">Success Stories</div>
                <h2 class="section-title">Success Stories</h2>
            </div>
            <div class="testimonials-grid">
                <div class="testimonial-card reveal"><img src="assets/images/testimonial-jasmine.png" alt="Jasmine testimonial"></div>
                <div class="testimonial-card reveal"><img src="assets/images/testimonial-ray.png" alt="Ray testimonial"></div>
                <div class="testimonial-card reveal"><img src="assets/images/testimonial-destiny.png" alt="Destiny testimonial"></div>
            </div>
        </div>
    </section>

    <section class="final-cta">
        <div class="container reveal">
            <img src="assets/images/stars-badge-2.png" alt="GTAC — Great Times Are Coming Financial">
            <h2>Start Your Financial Transformation Today</h2>
            <p>Become a GTAC Member Today. Your confidence, clarity, and credit strength begin here.</p>
            <a href="#packages" class="btn btn-outline">Become a GTAC Member Today</a>
        </div>
    </section>

    <footer class="footer">
        <div class="container">
            <div class="footer-grid">
                <div class="footer-col">
                    <h4>Quick Links</h4>
                    <ul>
                        <li><a href="https://gtacfinance.com/">Home</a></li>
                        <li><a href="https://gtacfinance.com/about-us/">About Us</a></li>
                        <li><a href="https://gtacfinance.com/contact-us/">Contact Us</a></li>
                    </ul>
                </div>
                <div class="footer-col">
                    <h4>Social Media</h4>
                    <div class="footer-social">
                        <a href="https://www.facebook.com/profile.php?id=61583194130610" aria-label="Facebook" target="_blank" rel="noopener">f</a>
                        <a href="https://www.instagram.com/gtacfinancial" aria-label="Instagram" target="_blank" rel="noopener">ig</a>
                        <a href="https://x.com/GreatTimes43768" aria-label="X" target="_blank" rel="noopener">x</a>
                        <a href="https://www.youtube.com/@GreatTimesAreComingNow" aria-label="Youtube" target="_blank" rel="noopener">yt</a>
                        <a href="https://www.tiktok.com/@gtacfinancial" aria-label="TikTok" target="_blank" rel="noopener">tt</a>
                    </div>
                </div>
            </div>
            <div class="footer-bottom">
                GTAC provides financial literacy and readiness programs. The GTAC Foundation, a separate nonprofit, provides complimentary credit support. No credit or financial outcomes are guaranteed. The satisfaction guarantee applies to program experience, not credit results.
            </div>
        </div>
    </footer>
"""
    return HEAD + body + FOOT


if __name__ == "__main__":
    html = build()
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote index.html ({len(html)} bytes)")

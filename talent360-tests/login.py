from playwright.sync_api import sync_playwright

# ── Credentials & URLs ───────────────────────────────────────
EMAIL    = "tahminasultana2609@gmail.com"
PASSWORD = ""
URL      = "https://talent360.serviq.limited/signin"
# ─────────────────────────────────────────────────────────────

def run():
    with sync_playwright() as p:

        # ── STEP 1: Launch the browser ────────────────────────
        # headless=False  → you can see the browser window open
        # slow_mo=800     → adds 800ms delay between each action
        #                   so you can follow along visually
        browser = p.chromium.launch(headless=False, slow_mo=800)

        # ── STEP 2: Open a new page (a browser tab) ───────────
        page = browser.new_page()

        # ── STEP 3: Navigate to the login page ────────────────
        # page.goto() loads a URL, just like typing it in the address bar
        print("➡  Opening login page...")
        page.goto(URL)

        # ── STEP 4: Wait for the page to fully load ───────────
        # "networkidle" means no more network requests are happening
        # This makes sure all elements are rendered before we interact
        page.wait_for_load_state("networkidle")

        # ── STEP 5: Fill in the Email field ───────────────────
        # page.fill(selector, value) clears the field and types the value
        # 'input[type="email"]' targets the <input> with type="email"
        print("📧  Entering email...")
        page.fill('input[type="email"]', EMAIL)

        # ── STEP 6: Fill in the Password field ────────────────
        # Same as above but targets the password input
        print("🔑  Entering password...")
        page.fill('input[type="password"]', PASSWORD)

        # ── STEP 7: Click the Sign In button ──────────────────
        # 'button[type="submit"]' targets the blue Sign In button
        print("🖱   Clicking Sign In button...")
        page.click('button[type="submit"]')

        # ── STEP 8: Wait for dashboard to load after login ────
        # After clicking Sign In the browser navigates to the dashboard
        # We wait until it fully loads before doing the next action
        print("⏳  Waiting for dashboard to load...")
        page.wait_for_load_state("networkidle")

        # ── STEP 9: Verify login was successful ───────────────
        # If login worked, the URL will NO LONGER contain "signin"
        if "signin" in page.url:
            print("❌  Login FAILED. Check your credentials.")
            browser.close()
            return
        print(f"✅  Login SUCCESSFUL! Current page: {page.url}")

        # ── STEP 10: Click the JOBS button in the sidebar ─────
        # The sidebar has icon buttons stacked vertically.
        # The 2nd button is "Jobs" (briefcase icon).
        #
        # Strategy: grab all sidebar navigation links using
        # a CSS selector, then pick the second one [1] (0-indexed).
        #
        # 'nav a'  → all <a> anchor links inside a <nav> element
        # If that fails we fallback to the nth sidebar list item.
        print("📋  Clicking Jobs in the sidebar...")

        # Try to find all nav links and click the 2nd one
        sidebar_links = page.locator("nav a")

        # Wait until at least 2 sidebar links are visible
        sidebar_links.nth(1).wait_for(state="visible")

        # Click the 2nd sidebar link (index 1 = second item)
        sidebar_links.nth(1).click()

        # ── STEP 11: Wait for the Jobs page to load ───────────
        print("⏳  Waiting for Jobs page to load...")
        page.wait_for_load_state("networkidle")
        print(f"📄  Jobs page loaded: {page.url}")

        # ── STEP 12: Click the first job listing ──────────────
        # On the Jobs page we can see job cards (e.g. "Frontend Developer").
        # We look for clickable job cards and click the very first one.
        #
        # The job cards appear to be inside a grid. We look for
        # any clickable card or link that leads to a job detail page.
        print("💼  Clicking the first job listing...")

        # Wait for job cards to appear on the page
        # We target any <a> or clickable card inside the main content area
        first_job = page.locator("main a, [class*='job'] a, [class*='card'] a").first
        first_job.wait_for(state="visible")
        first_job.click()

        # ── STEP 13: Wait for the Job Detail page to load ─────
        print("⏳  Waiting for job detail page...")
        page.wait_for_load_state("networkidle")
        print(f"🎉  Job detail page loaded: {page.url}")

        # ── STEP 14: Keep browser open so you can see the result
        # wait_for_timeout is in milliseconds → 5000ms = 5 seconds
        print("👀  Keeping browser open for 5 seconds...")
        page.wait_for_timeout(5000)

        # ── STEP 15: Close the browser ────────────────────────
        browser.close()
        print("🚪  Browser closed. Script complete!")

if __name__ == "__main__":
    run()

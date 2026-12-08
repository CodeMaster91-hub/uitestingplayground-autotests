from playwright.sync_api import sync_playwright

def inspect_visibility():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("http://uitestingplayground.com/visibility")
        
        buttons = {
            "Hide": "#hideButton",
            "Removed": "#removedButton",
            "Zero Width": "#zeroWidthButton",
            "Overlapped": "#overlappedButton",
            "Opacity": "#transparentButton",
            "Invisible": "#invisibleButton",
            "Not Displayed": "#notdisplayedButton",
            "Offscreen": "#offscreenButton"
        }
        
        print("--- ДО НАЖАТИЯ HIDE ---")
        for name, selector in buttons.items():
            loc = page.locator(selector)
            visible = loc.is_visible()
            # Пытаемся получить background-color
            bg_color = loc.evaluate("el => window.getComputedStyle(el).backgroundColor") if visible or name != "Removed" else "N/A"
            opacity = loc.evaluate("el => window.getComputedStyle(el).opacity") if visible or name != "Removed" else "N/A"
            display = loc.evaluate("el => window.getComputedStyle(el).display") if visible or name != "Removed" else "N/A"
            visibility = loc.evaluate("el => window.getComputedStyle(el).visibility") if visible or name != "Removed" else "N/A"
            
            print(f"{name:15}: visible={visible}, bg={bg_color}, opacity={opacity}, display={display}, visibility={visibility}")

        page.click("#hideButton")
        page.wait_for_timeout(1000) # Даем время на анимации если есть

        print("\n--- ПОСЛЕ НАЖАТИЯ HIDE ---")
        for name, selector in buttons.items():
            loc = page.locator(selector)
            visible = loc.is_visible()
            
            try:
                bg_color = loc.evaluate("el => window.getComputedStyle(el).backgroundColor")
                opacity = loc.evaluate("el => window.getComputedStyle(el).opacity")
                display = loc.evaluate("el => window.getComputedStyle(el).display")
                visibility = loc.evaluate("el => window.getComputedStyle(el).visibility")
                width = loc.evaluate("el => el.offsetWidth")
                height = loc.evaluate("el => el.offsetHeight")
            except Exception as e:
                bg_color = opacity = display = visibility = width = height = f"Error: {str(e)[:20]}"

            print(f"{name:15}: visible={visible}, bg={bg_color}, opacity={opacity}, display={display}, visibility={visibility}, size={width}x{height}")

        browser.close()

if __name__ == "__main__":
    inspect_visibility()

from playwright.sync_api import sync_playwright

class BrowserHandler:
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

    def start_browser(self):
        """Starts the browser implementation."""
        if self.page:
            return  # Already started

        self.playwright = sync_playwright().start()
        # headless=False to allow user to see and interact
        self.browser = self.playwright.chromium.launch(headless=False)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

    def check_content(self, selector, keyword, scope):
        """
        Refreshes the page and checks if the keyword exists in the element(s) found by selector.
        scope: 'Self', 'Child', 'Sibling'
        """
        if not self.page:
            return False, "Browser not started"

        try:
            # Refresh to get latest data
            self.page.reload()
            self.page.wait_for_load_state('domcontentloaded') # Wait for load
            
            # Find elements
            # We use verify logic based on scope
            # Note: Scope is a bit ambiguous in implementation. 
            # If selector is the container, 'Child' means check text of children.
            # 'Self' means check text of the element itself.
            # 'Sibling' implies the selector finds a neighbor? 
            # Usually users select the target element directly.
            # I will interpret:
            # - Self: The text of the element found by selector.
            # - Child: The text of all descendant elements.
            # - Sibling: The text of following siblings.
            
            # Default lookup
            locator = self.page.locator(selector)
            
            # If nothing found, return False
            if locator.count() == 0:
                print(f"Element not found: {selector}")
                return False, "Element not found"

            found = False
            
            # We iterate over all matches of the selector (if multiple)
            count = locator.count()
            for i in range(count):
                element = locator.nth(i)
                text_content = ""
                
                if scope == "Self":
                    text_content = element.inner_text()
                elif scope == "Child":
                    # inner_text() actually includes children text usually.
                    # But maybe they want specifically *only* children?
                    # Generally inner_text covers both Self and Child.
                    # Let's assume inner_text is sufficient for both.
                    text_content = element.inner_text() 
                elif scope == "Sibling":
                    # Playwright doesn't have a direct "next_sibling" text fetch easily without eval
                    # We can use slightly generic xpath or js
                    # evaluate_handle or similar.
                    # Let's try to get the text of the next sibling.
                    text_content = element.evaluate("el => el.nextElementSibling ? el.nextElementSibling.innerText : ''")
                
                if keyword in text_content:
                    found = True
                    break
            
            return found, "Checked"

        except Exception as e:
            print(f"Error checking content: {e}")
            return False, str(e)

    def close(self):
        if self.page:
            self.page.close()
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
        
        self.page = None
        self.context = None
        self.browser = None
        self.playwright = None

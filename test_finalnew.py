from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_amazon_add_book_to_cart():
    options = Options()
    options.add_argument("start-maximized")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36")
    
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 15)

    try:
        # 1. Go to Amazon
        driver.get("https://www.amazon.com/")
        print("Navigated to Amazon.")

        # 2. Accept cookies if shown
        try:
            accept_btn = WebDriverWait(driver, 3).until(
                EC.element_to_be_clickable((By.ID, "sp-cc-accept"))
            )
            accept_btn.click()
            print("Accepted cookies.")
        except:
            print("No cookie popup.")

        # 3. Search for a more specific keyword to avoid landing page
        search_box = wait.until(EC.presence_of_element_located((By.ID, "twotabsearchtextbox")))
        search_box.send_keys("python programming books")
        search_box.send_keys(Keys.RETURN)
        print("Searched for books.")

        # 4. Wait and get search results
        product_selector = "div.s-main-slot div[data-component-type='s-search-result']"
        products = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, product_selector)))
        print(f"Found {len(products)} products.")

        # 5. Select the 3rd product
        third_product = products[2]
        products = [p for p in products if "Sponsored" not in p.text]
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", third_product)
        time.sleep(1)
        third_product_link = third_product.find_element(By.CSS_SELECTOR, "a.a-link-normal.s-no-outline")
        product_title = third_product_link.text
        third_product_link.click()
        print(f"Clicked on 3rd product: {product_title}")

        # 6. Switch to new tab if opened
        if len(driver.window_handles) > 1:
            driver.switch_to.window(driver.window_handles[1])

        # 7. Add to cart
        add_to_cart_btn = wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-button")))
        driver.execute_script("arguments[0].scrollIntoView({ behavior: 'smooth', block: 'center' });", add_to_cart_btn)
        time.sleep(1)
        add_to_cart_btn.click()
        print("Clicked 'Add to cart'.")

        # 8. Verify added to cart
        confirmation = wait.until(
           EC.presence_of_element_located((By.ID, "NATC_SMART_WAGON_CONF_MSG_SUCCESS"))
)
        assert "Added" in confirmation.text or confirmation.is_displayed()
        assert "Added to cart" in confirmation.text

        
        print("✅ Book successfully added to cart!")

    except Exception as e:
        print("❌ Automation failed:", e)
        driver.save_screenshot("error_debug.png")
        print("Screenshot saved: error_debug.png")
        assert False, f"Test failed: {e}"

    finally:
        time.sleep(3)
        driver.quit()
if __name__ == "__main__":
    test_amazon_add_book_to_cart()

# from selenium import webdriver
# from selenium.common.exceptions import TimeoutException
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import WebDriverWait
#
# URL = "https://www.saucedemo.com/"
# USERNAME = "locked_out_user"
# PASSWORD = "secret_sauce"
#
# driver = webdriver.Chrome()
# wait = WebDriverWait(driver, 6)
#
# try:
#   driver.get(URL)
#
#   wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(
#       USERNAME
#   )
#   driver.find_element(By.ID, "password").send_keys(PASSWORD)
#
#
#   driver.find_element(By.ID, "login-button").click()
#
#
#   try:
#     error_el = wait.until(
#         EC.visibility_of_element_located(
#             (By.CSS_SELECTOR, "[data-test='error']")
#         )
#     )
#     print("ავტორიზაცია ვერ შესრულდა. შეტყობინება:", error_el.text)
#   except TimeoutException:
#     if "/inventory.html" in driver.current_url:
#       print("ავტორიზაცია წარმატებით გაიარა:", driver.current_url)
#     else:
#       print("უცნობი მდგომარეობა. URL:", driver.current_url)
#
# finally:
#   driver.quit()


#2 დავალება

# from selenium import webdriver
# from selenium.common.exceptions import TimeoutException
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import WebDriverWait
#
# URL = "https://www.saucedemo.com/"
# USERNAME = "performance_glitch_user"
# PASSWORD = "secret_sauce"
#
# driver = webdriver.Chrome()
# wait = WebDriverWait(driver, 20)
#
# try:
#   driver.get(URL)
#
#   wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(
#       USERNAME
#   )
#   driver.find_element(By.ID, "password").send_keys(PASSWORD)
#   driver.find_element(By.ID, "login-button").click()
#
#   try:
#     wait.until(EC.url_contains("/inventory.html"))
#     print("ავტორიზაცია წარმატებულია:", driver.current_url)
#
#     driver.find_element(By.ID, "react-burger-menu-btn").click()
#     logout_btn = wait.until(
#         EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
#     )
#     logout_btn.click()
#
#     wait.until(EC.visibility_of_element_located((By.ID, "login-button")))
#     print("Logout შესრულდა წარმატებით.")
#
#   except TimeoutException:
#     errors = driver.find_elements(By.CSS_SELECTOR, "[data-test='error']")
#     if errors:
#       print("ავტორიზაცია ვერ შესრულდა. შეტყობინება:", errors[0].text)
#     else:
#       print("დრო ამოიწურა, მაგრამ error არ ჩანს. URL:", driver.current_url)
#
# finally:
#   driver.quit()

#3 დავალება

# from selenium import webdriver
# from selenium.common.exceptions import TimeoutException
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import WebDriverWait
#
# URL = "https://www.saucedemo.com/"
# USERNAME = "problem_user"
# PASSWORD = "secret_sauce"
#
# driver = webdriver.Chrome()
# wait = WebDriverWait(driver, 15)
#
# try:
#   driver.get(URL)
#
#   wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(
#       USERNAME
#   )
#   driver.find_element(By.ID, "password").send_keys(PASSWORD)
#   driver.find_element(By.ID, "login-button").click()
#
#   try:
#     wait.until(EC.url_contains("/inventory.html"))
#     print("ავტორიზაცია წარმატებულია:", driver.current_url)
#
#     add_buttons = wait.until(
#         EC.presence_of_all_elements_located(
#             (By.CSS_SELECTOR, "button[id^='add-to-cart']")
#         )
#     )
#     add_buttons[0].click()
#     add_buttons[1].click()
#
#     badge_text = driver.find_element(
#         By.CLASS_NAME, "shopping_cart_badge"
#     ).text
#     print(f"კალათაში დამატების შემდეგ badge: {badge_text}")
#
#     remove_buttons = driver.find_elements(
#         By.CSS_SELECTOR, "button[id^='remove']"
#     )
#     print(f"ნაპოვნია {len(remove_buttons)} Remove ღილაკი.")
#
#     for btn in remove_buttons:
#       btn.click()
#
#     remaining = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
#     if remaining:
#       print(
#           f"ERROR / BUG: წაშლის შემდეგ კალათაში მაინც დარჩა {remaining[0].text}"
#           " ნივთი."
#       )
#     else:
#       print("კალათა წარმატებით გასუფთავდა.")
#
#     # 4. Logout
#     driver.find_element(By.ID, "react-burger-menu-btn").click()
#     logout_btn = wait.until(
#         EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
#     )
#     logout_btn.click()
#     wait.until(EC.visibility_of_element_located((By.ID, "login-button")))
#     print("Logout შესრულდა.")
#
#   except TimeoutException:
#     errors = driver.find_elements(By.CSS_SELECTOR, "[data-test='error']")
#     if errors:
#       print("ავტორიზაციის error:", errors[0].text)
#     else:
#       print("ავტორიზაცია ვერ დადასტურდა. URL:", driver.current_url)
#
# finally:
#   driver.quit()

#4
# import time
# from selenium import webdriver
# from selenium.common.exceptions import TimeoutException
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import Select, WebDriverWait
#
# URL = "https://www.saucedemo.com/"
# USERNAME = "standard_user"
# PASSWORD = "secret_sauce"
#
# driver = webdriver.Chrome()
# wait = WebDriverWait(driver, 15)
#
#
# def open_and_return_social(locator, name):
#   main_handle = driver.current_window_handle
#   old_handles = set(driver.window_handles)
#
#   link = wait.until(EC.element_to_be_clickable(locator))
#   link.click()
#
#   time.sleep(2)
#   new_handles = [h for h in driver.window_handles if h not in old_handles]
#
#   if new_handles:
#     driver.switch_to.window(new_handles[0])
#     print(f"{name} გაიხსნა ახალ tab-ში. URL:", driver.current_url)
#     driver.close()
#     driver.switch_to.window(main_handle)
#   else:
#     print(f"{name} გაიხსნა. URL:", driver.current_url)
#     driver.back()
#
#   wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "footer")))
#
#
# try:
#   driver.get(URL)
#
#   wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(
#       USERNAME
#   )
#   driver.find_element(By.ID, "password").send_keys(PASSWORD)
#   driver.find_element(By.ID, "login-button").click()
#
#   try:
#     wait.until(EC.url_contains("/inventory.html"))
#     print("ავტორიზაცია წარმატებულია:", driver.current_url)
#
#     add_buttons = wait.until(
#         EC.presence_of_all_elements_located(
#             (By.CSS_SELECTOR, "button[id^='add-to-cart']")
#         )
#     )
#     add_buttons[0].click()
#     add_buttons[1].click()
#     print("2 ნივთი დაემატა კალათაში.")
#
#     time.sleep(5)
#     driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
#     remove_btns = wait.until(
#         EC.presence_of_all_elements_located(
#             (By.CSS_SELECTOR, "button[id^='remove']")
#         )
#     )
#     remove_btns[0].click()
#     print("1 ნივთი წაიშალა კალათიდან.")
#
#     driver.find_element(By.ID, "continue-shopping").click()
#     wait.until(EC.url_contains("/inventory.html"))
#
#     first_item = wait.until(
#         EC.element_to_be_clickable((By.CLASS_NAME, "inventory_item_name"))
#     )
#     first_item.click()
#     wait.until(EC.url_contains("/inventory-item.html"))
#     print("შევედით პროდუქტზე:", driver.current_url)
#
#     time.sleep(5)
#     driver.back()
#     wait.until(EC.url_contains("/inventory.html"))
#     print("დავბრუნდით მთავარ გვერდზე:", driver.current_url)
#
#     sort_select = Select(
#         wait.until(
#             EC.element_to_be_clickable(
#                 (By.CLASS_NAME, "product_sort_container")
#             )
#         )
#     )
#     sort_select.select_by_value("hilo")
#     print("ფასები დალაგდა High to Low.")
#
#     open_and_return_social(
#         (By.CSS_SELECTOR, "footer a[href*='facebook.com']"), "Facebook"
#     )
#     open_and_return_social(
#         (By.CSS_SELECTOR, "footer a[href*='linkedin.com']"), "LinkedIn"
#     )
#
#     driver.find_element(By.ID, "react-burger-menu-btn").click()
#     logout_btn = wait.until(
#         EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
#     )
#     logout_btn.click()
#     wait.until(EC.visibility_of_element_located((By.ID, "login-button")))
#     print("Logout შესრულდა.")
#
#   except TimeoutException:
#     errors = driver.find_elements(By.CSS_SELECTOR, "[data-test='error']")
#     if errors:
#       print("ავტორიზაციის error:", errors[0].text)
#     else:
#       print("ავტორიზაცია ვერ დადასტურდა. URL:", driver.current_url)
#
# finally:
#   driver.quit()
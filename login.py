from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Login:
    # 로그인 및 페이지 이동
    def navigate_to_report(driver, url, username, password):
        driver.get(url)

        # --- [A] 로그인 과정 (가정) ---
        # 실제 OrderQueen 사이트의 로그인 요소(ID, PW 입력창, 로그인 버튼)의 
        # ID/Name/XPath 등을 확인하여 여기에 적용해야 합니다.
        try:
            # ID 입력
            driver.find_element(By.ID, 'userId').send_keys(username)
            # PW 입력
            driver.find_element(By.ID, 'pw').send_keys(password)
            # 로그인 버튼 클릭
            driver.find_element(By.XPATH, '//*[@id="btnLoginNew"]').click()
            
            # 로그인이 완료될 때까지 대기
            WebDriverWait(driver, 20).until(
                EC.url_changes('로그인 후 이동될 URL의 일부') 
            )
            print("로그인 성공!")
            
        except Exception as e:
            print(f"로그인 중 오류 발생: {e}")
            driver.quit()
            return None
        
        return driver
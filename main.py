from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time # 페이지 로딩 대기를 위해 사용

import config
from login import Login
from navigator import Navigator
from setup import Setup
from data import Data
import gui  # 우리가 만든 껍데기(GUI) 불러오기

# 1. 실제 수행할 작업 (크롤링 로직)
def crawling_logic(user_id, user_pw, start_date, end_date):
    print("🚀 크롬 브라우저 실행 중...")
    
    # 객체 생성
    autonavigator = Navigator()
    setup_service = Setup()
    data_service = Data()

    driver = None
    try:
        driver = setup_service.setup_driver()
        
        # 로그인
        driver = Login.navigate_to_report(driver, config.LOGIN_URL, user_id, user_pw)
        
        if driver:
            # 메뉴 이동
            Navigator.Navigator_payment_type_sales(autonavigator, driver)
            
            # 데이터 추출 (GUI에서 받은 날짜 사용)
            data_service.extract_data(driver, start_date, end_date)
            
    except Exception as e:
        print(f"❌ 오류 발생: {e}")
    finally:
        if driver:
            print("👋 5초 후 종료합니다.")
            time.sleep(5)
            driver.quit()

# 2. 프로그램 시작점
if __name__ == "__main__":
    # GUI에게 내 로직(crawling_logic)을 전달하며 실행시킴
    gui.start_gui(crawling_logic)
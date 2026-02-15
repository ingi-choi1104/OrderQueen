from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class Setup:
    # 1. 웹 드라이버 설정 및 실행
    def setup_driver(self):
        # Chrome 드라이버를 자동으로 설치하고 경로를 설정
        service = Service(ChromeDriverManager().install())
        # 브라우저가 사용자에게 보이지 않게 실행하는 옵션 (선택 사항)
        # options = webdriver.ChromeOptions()
        # options.add_argument('headless')
        # driver = webdriver.Chrome(service=service, options=options)
        driver = webdriver.Chrome(service=service)
        driver.implicitly_wait(10) # 요소를 찾을 때까지 최대 10초 대기
        return driver
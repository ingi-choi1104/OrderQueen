from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class Navigator:
    def Navigator_payment_type_sales(self, driver):

        # --- 비밀번호 변경 팝업 처리 (추가된 부분) ---
        try:
            # 1. '취소' 버튼이 나타날 때까지 기다립니다.
            # 주의: 'cancel_button_id'를 실제 팝업 창의 '취소' 버튼 ID로 변경해야 합니다!
            cancel_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.ID, 'user-info-close'))
            )
            
            # 2. '취소' 버튼 클릭
            cancel_button.click()
            print("비밀번호 변경 팝업 '취소' 버튼 클릭 완료.")
            
            # 팝업이 닫힐 때까지 잠시 대기
            time.sleep(1) 
            
        except Exception as e:
            # 팝업이 안 나타나는 경우(오류가 발생)는 무시하고 다음 단계로 진행합니다.
            # 만약 팝업이 항상 나타난다면, 이 부분을 에러 처리하지 않도록 수정할 수 있습니다.
            print("비밀번호 변경 팝업이 나타나지 않거나 취소 버튼 클릭 중 오류가 발생했습니다. (다음 단계로 진행)")
            
    # --- [C] "유형별 매출현황" -> "결제유형별" 페이지 이동 (XPATH 및 CLASS 사용) ---
        try:
            # 1. "유형별 매출현황" 메뉴 클릭 (h2 태그이므로 XPath 또는 Class로 접근)
            MENU_MAIN_TEXT = '유형별 매출현황'
            
            # 텍스트 기반 XPath 시도 (가장 일반적인 형태)
            try:
                menu_main = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, f"//h2[contains(., '{MENU_MAIN_TEXT}')]"))
                )
            except:
                # 텍스트 XPath 실패 시, HTML 이미지에서 확인된 class 이름을 사용합니다.
                menu_main = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.CLASS_NAME, 'left-menu.crp.on'))
                )
                
            menu_main.click()
            print("메인 메뉴 '유형별 매출현황' 펼치기 성공.")
            
            
            # 2. "결제유형별" 하위 메뉴 클릭 (펼쳐진 후 링크 텍스트로 접근)
            menu_sub = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.LINK_TEXT, '결제유형별'))
            )
            menu_sub.click()
            
            # 데이터 로딩 대기
            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.TAG_NAME, 'table')) 
            )
            print("결제유형별 페이지 이동 성공 및 데이터 로딩 완료.")
            
        except Exception as e:
            print(f"페이지 이동 중 오류 발생: {e}")
            driver.quit()
            return None

        return driver
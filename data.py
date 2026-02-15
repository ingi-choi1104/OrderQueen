import tkinter as tk
from tkinter import simpledialog
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
import os
from datetime import date, timedelta

class Data:
    def extract_data(self,driver, start_date, end_date):
        
        if not start_date or not end_date:
            print("날짜가 입력되지 않아 프로그램을 종료합니다.")
            return
        else:
            print("조회 시작일:", start_date, "조회 종료일:", end_date)
        
        # === [중요] 여기부터 데이터 추출 로직입니다 ===
        try:
            start_date_input_id = 'schSDate' 
            end_date_input_id = 'schEDate'
            search_button_xpath = '//*[@id="btn-search"]' 
            
            # 날짜 입력 및 조회
            driver.execute_script(f"document.getElementById('schSDate').value = '{start_date}'")
            driver.execute_script(f"document.getElementById('schEDate').value = '{end_date}'")
            driver.find_element(By.XPATH, '//*[@id="btn-search"]').click()
            time.sleep(3)
            
            # 4. 표 데이터 추출 (Pandas 활용)
            # 현재 페이지의 HTML을 가져옵니다.
            html = driver.page_source
            
            # HTML 내의 모든 <table>을 찾아서 데이터프레임 리스트로 변환
            dfs = pd.read_html(html, header=0, thousands=',')
        
            target_df = None
            
            # 제대로 된 표 찾기
            for df in dfs:
                # 복잡한 헤더(MultiIndex) 단순화
                if isinstance(df.columns, pd.MultiIndex):
                    df.columns = [' '.join([str(c) for c in col]).strip() for col in df.columns.values]
                
                # 공백 제거
                df.columns = df.columns.astype(str).str.replace(' ', '')
                
                # '결제유형'과 '실매출액' 열이 있는지 확인
                cols = df.columns.tolist()
                if any('결제유형' in c for c in cols) and any('실매출액' in c for c in cols):
                    target_df = df
                    break
            
            if target_df is None:
                print("❌ 데이터를 찾을 수 없습니다.")
            else:
                # 컬럼 이름 찾기 (정확한 매칭을 위해)
                type_col = [c for c in target_df.columns if '결제유형' in c][0]
                amount_col = [c for c in target_df.columns if '실매출액' in c][0]

                # 데이터 정제 (합계 행 제거, 숫자 변환)
                df_clean = target_df[~target_df[type_col].astype(str).str.contains('합계|총계')].copy()
                df_clean[amount_col] = pd.to_numeric(
                    df_clean[amount_col].astype(str).str.replace(',', ''), errors='coerce'
                ).fillna(0).astype(int)

                # 계산
                card_sum = df_clean[df_clean[type_col] == '카드'][amount_col].sum()
                cash_sum = df_clean[df_clean[type_col] == '현금'][amount_col].sum()
                receipt_sum = df_clean[df_clean[type_col] == '현금영수증'][amount_col].sum()

                # 결과 출력
                print("\n" + "="*40)
                print(f"📊 [{start_date} ~ {end_date}] 매출 집계")
                print("="*40)
                print(f"💳 카드 매출       : {card_sum:,} 원")
                print(f"💵 현금 매출       : {cash_sum:,} 원")
                print(f"🧾 현금영수증 매출 : {receipt_sum:,} 원")
                print("-" * 40)
                print(f"💰 총 합계         : {card_sum + cash_sum + receipt_sum:,} 원")
                print("="*40)
                
                # 엑셀 파일 저장
                try:
                    save_data = {
                        '조회 시작일': [start_date, start_date, start_date],
                        '조회 종료일': [end_date, end_date, end_date],
                        '구분': ['현금 매출', '현금영수증 매출', '카드 매출'],
                        '금액': [cash_sum, receipt_sum, card_sum]
                    }
                    
                    result_df = pd.DataFrame(save_data)
                    file_name = f"[{start_date} ~ {end_date}] 매출 집계.xlsx"
                    result_df.to_excel(file_name, index=False)
                    
                    print(f"\n💾 엑셀 파일 저장 완료: {os.path.abspath(file_name)}")
                    
                    # [추가된 기능] 엑셀 파일 자동으로 열기 (Windows 전용)
                    try:
                        print("📂 엑셀 파일을 엽니다...")
                        os.startfile(file_name)
                    except Exception as e:
                        print(f"⚠️ 파일 열기 실패 (직접 열어주세요): {e}")
                    
                except Exception as e:
                    print(f"\n❌ 엑셀 저장 실패: {e}")

        except Exception as e:
            print(f"데이터 추출 중 오류 발생: {e}")
            
        finally:
            # 확인을 위해 잠시 대기 후 종료
            time.sleep(10)
            driver.quit()
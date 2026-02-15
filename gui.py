import tkinter as tk
from tkinter import scrolledtext, messagebox
import threading
import sys
from datetime import date, timedelta
import config # 기본값 설정을 위해 config만 참조

# 로그 출력을 위한 클래스
class PrintLogger:
    def __init__(self, text_widget):
        self.text_widget = text_widget
    def write(self, msg):
        self.text_widget.config(state='normal')
        self.text_widget.insert(tk.END, msg)
        self.text_widget.see(tk.END)
        self.text_widget.config(state='disabled')
    def flush(self): pass

def get_auto_date():
    today = date.today()
    weekday = today.weekday()
    if weekday == 0: return (today-timedelta(days=3)).strftime("%Y-%m-%d"), (today-timedelta(days=1)).strftime("%Y-%m-%d")
    elif weekday >= 5: 
        target = today - timedelta(days=(weekday-3))
        return target.strftime("%Y-%m-%d"), target.strftime("%Y-%m-%d")
    else: 
        yesterday = (today-timedelta(days=1)).strftime("%Y-%m-%d")
        return yesterday, yesterday

# [핵심] 화면을 띄우는 함수 (외부에서 실행할 로직 함수를 인자로 받음)
def start_gui(callback_func):
    root = tk.Tk()
    root.title("매출 자동 조회기")
    root.geometry("450x600")

    frame = tk.Frame(root, padx=20, pady=20)
    frame.pack(fill='x')

    # 입력창들
    tk.Label(frame, text="아이디").pack(anchor='w')
    entry_id = tk.Entry(frame, width=40); entry_id.pack(pady=5)
    entry_id.insert(0, config.USER_ID)

    tk.Label(frame, text="비밀번호").pack(anchor='w')
    entry_pw = tk.Entry(frame, width=40, show="*"); entry_pw.pack(pady=5)
    entry_pw.insert(0, config.USER_PW)

    s_date, e_date = get_auto_date()
    tk.Label(frame, text="시작 날짜").pack(anchor='w')
    entry_start = tk.Entry(frame, width=40); entry_start.pack(pady=5)
    entry_start.insert(0, s_date)

    tk.Label(frame, text="종료 날짜").pack(anchor='w')
    entry_end = tk.Entry(frame, width=40); entry_end.pack(pady=5)
    entry_end.insert(0, e_date)

    # 실행 버튼 클릭 이벤트
    def on_click():
        uid, upw = entry_id.get(), entry_pw.get()
        sd, ed = entry_start.get(), entry_end.get()
        
        if not uid or not upw:
            messagebox.showwarning("경고", "정보를 입력하세요")
            return

        btn.config(state='disabled', text="실행 중...")
        
        # 스레드로 외부에서 받은 함수(callback_func) 실행
        def task():
            callback_func(uid, upw, sd, ed) # 여기서 main의 로직이 실행됨
            btn.config(state='normal', text="실행 (Run)")
            
        threading.Thread(target=task, daemon=True).start()

    btn = tk.Button(frame, text="실행 (Run)", command=on_click, bg="lightblue", height=2)
    btn.pack(fill='x', pady=20)

    # 로그창
    log_window = scrolledtext.ScrolledText(root, height=15, state='disabled')
    log_window.pack(fill='both', padx=20, pady=20)
    
    # print 리다이렉션
    sys.stdout = PrintLogger(log_window)
    print("✅ 프로그램 준비 완료")

    root.mainloop()
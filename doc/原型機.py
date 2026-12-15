import traceback
import sys

def print_error_location():
    try:
        # 這裡嘗試執行可能引發錯誤的程式碼
        1 / 0
    except Exception:
        exc_type, exc_value, exc_traceback = sys.exc_info()
        # 提取堆疊跟蹤中的幀
        frames = traceback.extract_tb(exc_traceback)
        # 遍歷幀，列印出每個錯誤位置的檔案及行資訊
        #for frame in frames:
        #    filename, line, func, text = frame
        #    print(f'  File "{filename}", Line {line}, in {func}')
        #    print(f"    {text}")

#print_error_location()

def extract_error_indicator():
    try:
        # 嘗試執行可能引發錯誤的程式碼
        1 / 0
    except Exception:
        exc_type, exc_value, exc_traceback = sys.exc_info()
        # 格式化堆疊跟蹤
        formatted_traceback = traceback.format_exception(exc_type, exc_value, exc_traceback)
        # 遍歷堆疊跟蹤中的每一行
        for line in formatted_traceback:
            print(line, end = "")

#extract_error_indicator()
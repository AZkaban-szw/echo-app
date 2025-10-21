def echo():
    message = input("Please enter something: ")
    print(message) 

import sys 
def echo(): 
    shout = "-s" in sys.argv  # 检查是否输入了 -s 参数
    message = input("Type anything: ") 
    print(message.upper() if shout else message)  # 有 -s 就大写，没有就正常

if __name__ == "__main__": 
    echo()
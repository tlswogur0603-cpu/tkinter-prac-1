import tkinter as tk

def change_text():
    name = entry.get()
    label.config(text = f"{name}님 환영합니다!", fg = "green")

def reset_text():
    label.config(text = "이름을 입력하세요", fg = "black")
    result_label.config(text="숫자를 입력하고 계산을 누르세요", fg="gray")
    entry.delete(0, tk.END)
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)

def add_number():
    num1 = entry1.get()
    num2 = entry2.get()
    result = int(num1) + int(num2)
    result_label.config(text=f"연산 결과: {result}", fg="red")
    
root = tk.Tk()
root.title("간단한 GUI 프로그램")
root.geometry("400x350")

label = tk.Label(root, text ="이름을 입력하세요")   
label.grid(row = 0, column = 0, columnspan = 2, pady = 20)

result_label = tk.Label(root, text="숫자를 입력하고 계산을 누르세요", fg="gray")
result_label.grid(row=5, column=0, columnspan=2, pady=5)

entry = tk.Entry(root)
entry.grid(row = 1, column = 0, columnspan = 2, pady = 10)

calc_label = tk.Label(root, text="[ 숫자 계산기 ]", fg="blue")
calc_label.grid(row=3, column=0, columnspan=2, pady=10)

entry1 = tk.Entry(root)
entry1.grid(row =4, column=0, pady=10)

entry2 = tk.Entry(root)
entry2.grid(row =4, column=1, pady=10)

add_button = tk.Button(root, text="더하기 계산", command = add_number)
add_button.grid(row=6, column=0, columnspan=2, pady=10)

reset_add_button = tk.Button(root, text="초기화", command= reset_text)
reset_add_button.grid(row=7, column=0, columnspan=2, pady=10)

botton = tk.Button(root, text ="확인", command=change_text)
botton.grid(row = 2, column = 0, padx = 10)

reset_button = tk.Button(root, text = "초기화",command = reset_text)
reset_button.grid(row = 2, column = 1, padx = 10)

root.mainloop()
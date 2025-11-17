import tkinter as tk
from tkinter import ttk
from tkinter import messagebox as msgbox

def in_task():
    global combobox,combobox1
    w_1=tk.Toplevel()
    w_1.title('輸入')
    w_1.geometry("500x450")
    tk.Label(w_1, text='出發站:',font='12').place(x=10,y=20)
    values=["A1 臺北車站", "A2 三重站", "A3 新北產業園區站", "A4 新莊副都新站",
            "A5 泰山站", "A6 泰山貴和站", "A7 體育大學站", "A8 長庚醫院站",
            "A9 林口站", "A10 山鼻站", "A11 坑口站", "A12 機場第一航廈站",
            "A13 機場第二航廈站", "A14 機場旅館站", "A15 大園站", "A16 橫山站",
            "A17 領航站", "A18 高鐵桃園站", "A19 桃園體育園區站", "A20 興南站",
            "A21 環北站", "A22 老街溪站"]
    combobox=ttk.Combobox(w_1,values=values,width=10)
    combobox.place(x=80,y=25)
    tk.Label(w_1, text='目的地:',font='12').place(x=10,y=50)
    values1=["A1 臺北車站", "A2 三重站", "A3 新北產業園區站", "A4 新莊副都新站",
            "A5 泰山站", "A6 泰山貴和站", "A7 體育大學站", "A8 長庚醫院站",
            "A9 林口站", "A10 山鼻站", "A11 坑口站", "A12 機場第一航廈站",
            "A13 機場第二航廈站", "A14 機場旅館站", "A15 大園站", "A16 橫山站",
            "A17 領航站", "A18 高鐵桃園站", "A19 桃園體育園區站", "A20 興南站",
            "A21 環北站", "A22 老街溪站"]
    combobox1=ttk.Combobox(w_1,values=values1,width=10)
    combobox1.place(x=80,y=55)
    tk.Button(w_1,text='查詢',command=search).place(x=240,y=50)
    tk.Label(w_1, text='從「{n_combobox}」到「{n_combobox1}」的票價為:',font='12').place(x=240,y=60)
    w_1.mainloop()
def search():
    W_2=tk.Toplevel()
    n_combobox=combobox.get()
    n_combobox1=combobox1.get()
    fare= [      [25],
                 [30, 25],
                 [30, 25, 25],
                 [30, 25, 25, 25],
                 [45, 35, 25, 25, 25],
                 [65, 50, 25, 25, 25, 25],
                 [75, 55, 30, 30, 30, 25, 25],
                 [75, 55, 30, 30, 30, 25, 25, 25],
                 [115, 95, 70, 70, 70, 55, 35, 35, 35],
                 [125, 105, 80, 80, 80, 65, 45, 45, 45, 25],
                 [160, 140, 115, 115, 115, 80, 60, 60, 60, 25, 25],
                 [160, 140, 115, 115, 115, 80, 60, 60, 60, 25, 25, 25],
                 [160, 140, 115, 115, 115, 80, 60, 60, 60, 25, 25, 25, 25],
                 [155, 145, 120, 120, 120, 85, 65, 65, 65, 30, 25, 25, 25, 25],
                 [155, 155, 130, 130, 130, 95, 75, 75, 75, 40, 30, 25, 25, 25, 25],
                 [155, 155, 135, 135, 135, 105, 85, 85, 85, 45, 35, 25, 25, 25, 25, 25],
                 [155, 155, 145, 145, 145, 110, 90, 90, 90, 55, 45, 35, 35, 35, 25, 25, 25],
                 [155, 155, 150, 150, 150, 120, 100, 100, 100, 60, 50, 40, 40, 40, 30, 25, 25, 25],
                 [155, 155, 155, 155, 155, 135, 115, 115, 115, 75, 65, 55, 55, 55, 40, 30, 25, 25, 25],
                 [155, 155, 155, 155, 155, 155, 120, 120, 120, 80, 70, 65, 65, 65, 50, 40, 30, 25, 25, 25],
                 [155, 155, 155, 155, 155, 155, 125, 125, 125, 85, 75, 65, 65, 65, 55, 45, 35, 30, 25, 25, 25]]
    stations = ["A1 臺北車站", "A2 三重站", "A3 新北產業園區站", "A4 新莊副都新站",
                "A5 泰山站", "A6 泰山貴和站", "A7 體育大學站", "A8 長庚醫院站",
                "A9 林口站", "A10 山鼻站", "A11 坑口站", "A12 機場第一航廈站",
                "A13 機場第二航廈站", "A14 機場旅館站", "A15 大園站", "A16 橫山站",
                "A17 領航站", "A18 高鐵桃園站", "A19 桃園體育園區站", "A20 興南站",
                "A21 環北站", "A22 老街溪站"
    ]
    if n_combobox not in stations or n_combobox1 not in stations:
        msgbox.showwarning('錯誤',"站名不存在")
    elif n_combobox == n_combobox1:
        msgbox.showwarning('錯誤',"起點與終點不可相同")
    else:
        i = stations.index(a)
        j = stations.index(b)
        row = max(i, j)
        col = min(i, j)
        price = fare[row - 1][col]
        #msgbox.showwarning('票價',f"從「{n_combobox}」到「{n_combobox1}」的票價為：{price} 元")
        label = tk.Label(w_2, text="{price}", font= 14).place(x=300,y=60)
     w_2.mainloop()
win=tk.Tk()
win.title('機場捷運票價查詢系統')
win.geometry("300x150")
menu = tk.Menu(win)#產生第一層功能表    
win.config(menu=menu)#綁定功能表
maintain_menu = tk.Menu(menu,tearoff = False)  # 建立子選單，tearoff = False不要有虛線
menu.add_cascade(label="機場捷運票價查詢",menu=maintain_menu,font='30')#設定子選單的名稱
maintain_menu.add_command(label="輸入出發地與目的地",command=in_task,font='18')#增加子選單內第一個項目
win.mainloop()



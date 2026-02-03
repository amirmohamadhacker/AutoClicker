from tkinter import *
from tkinter import ttk
import customtkinter
import pyautogui
import webbrowser
import time
from tkinter import messagebox

#Make Window

root = customtkinter.CTk()

#setting of Window

root.title("Auto clicker")
root.geometry("300x500")
root.resizable(False,False)

#for Start Button

def start():
    
    try :
        Timer=EntryNumber.get()
        Timer=int(Timer)
        messagebox.showinfo(title="شروع",
                            message="تا شروع برنامه 5 ثانیه باقی مانده است")
        time.sleep(5)
        for i in range(1,Timer+1):
            pyautogui.click()
            

    except ValueError :
        messagebox.showerror(title="خطا",
                             message="فیلد را پر کنید و از گذاشتن هر چیزی غیر از عدد خود داری فرمایید")

def ExitButton1():
    AskYesNoForExit=messagebox.askokcancel(title="خروج",
                                           message="ایا میخواهید خارج شوید")
    
    if AskYesNoForExit == True :
        quit()
    
    else:
        pass

def GuideButton1():
    messagebox.showinfo(title="راهنما",
                        message="سلام به برنامه اتو کلیکر برای ویندوز خوش امدید و بریم برای اموزش اول از همه دکمه قرمز رنگ دکمه خروج هست و پس از فشردن کلید یک پبام برای اطمینان از تصمیمتان ارسال میشود با قبول کردن ان شما از برنامه خارج خواهید شد دکمه بعدی دکمه راهنما است و دکمه اخر دکمه چنل من در گیت هاب است خب  این برنامه چطوری کار میکنه اول از همه یک عدد رو وارد میکنیم عدد باید روند باشه سپس دکمه استارت رو میزنیم و بعد از چند ثانیه اتو کلیکر فعال خواهد شد")
#My Github link
def AboutMe1():
    webbrowser.open("https://github.com/amirmohamadhacker")

#make button
ButtonStart=customtkinter.CTkButton(root,
                                    text="Start",
                                    command=start)
#Show button

ButtonStart.place(x=84,y=290)

#Entery box for enter number

EntryNumber=customtkinter.CTkEntry(root,
                                   width=200,
                                   height=35)

#Show Entery box

EntryNumber.place(x=53,y=150)

#make button

ExitButton=customtkinter.CTkButton(root,
                                   text="Exit",
                                   width=40,
                                   height=10,
                                   fg_color="#E8003E",
                                   command=ExitButton1)

#Show button

ExitButton.place(x=5,y=5)

#make button

GuideButton=customtkinter.CTkButton(root,
                                    text="Giude",
                                    width=10,
                                    height=10,
                                    fg_color="#DB9509",
                                    command=GuideButton1)
#Show button

GuideButton.place(x=47+5,y=5)

#make button

AboutButton=customtkinter.CTkButton(root,
                                    text="Channel",
                                    width=10,
                                    height=10,
                                    fg_color="#7707D9",
                                    command=AboutMe1)
#Show button

AboutButton.place(x=105,y=5)


#loop for Window

root.mainloop()

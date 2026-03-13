#*************************************************
#       RFID 008
#
#
#

from tkinter import *
from tkinter import messagebox
import tkinter
import threading
import os, sys, time
import fdb
from datetime import datetime


class MyTkApp(threading.Thread):
    def __init__(self):
        threading.Thread.__init__(self)
        self.start()

    #Set new attendance
    def set_RFID(self):
        global find_rfid
        find_rfid=str(self.RFID.get())

    def save_logbook(self):
        global manual_ATTENDANCE

        manual_ATTENDANCE[0]=str(self.ONSITEID.get())
        manual_ATTENDANCE[1]=str(self.ONSITE.get())
        manual_ATTENDANCE[2]=str(self.ONSITEDATE.get())
        manual_ATTENDANCE[3]=str(self.ONSITETIME.get())
        manual_RFID()
        #self.RFIDNAME.set(info_message)
        self.cancel_logbook()
        
    def start_search(self):
        global manual_ATTENDANCE

        manual_ATTENDANCE[0]=str(self.ONSITEID.get())
        manual_ATTENDANCE[1]=str(self.ONSITE.get())
        manual_ATTENDANCE[2]=str(self.ONSITEDATE.get())
        manual_ATTENDANCE[3]=str(self.ONSITETIME.get())
        #manual_RFID()
        search_RFID()
        self.cancel_logbook()

    def load_Display(self):
        global info_message
        global index_search
        global add_ATTENDANCE
        
        load_RFID()
        if add_ATTENDANCE == 1:
            if str(manual_ATTENDANCE[0]) == "": self.IDimg=tkinter.PhotoImage(file="")
            else: self.IDimg=tkinter.PhotoImage(file=r"C:\Users\SMARTQ\Downloads\trylng\winrfid08\\"+manual_ATTENDANCE[0]+".pbm")
            self.label007.configure(image=self.IDimg)
            self.RFIDNAME.set(manual_ATTENDANCE[1])
            self.RFIDDATE.set(manual_ATTENDANCE[2])
            self.RFIDTIME.set(str(manual_ATTENDANCE[4])+"\n(TIME OUT)")
            self.RFIDTIMEOUT.set(str(manual_ATTENDANCE[3])+"\n(TIME IN)")
            self.ONSITE.set("")
            self.ONSITEID.set("")
            self.ONSITEDATE.set("")
            self.ONSITETIME.set("")
            self.RFID.set("")
            
        else:
            if str(manual_ATTENDANCE[0]) == "": self.IDimg=tkinter.PhotoImage(file="")
            else: self.IDimg=tkinter.PhotoImage(file=r"C:\Users\SMARTQ\Downloads\trylng\winrfid08\\"+manual_ATTENDANCE[0]+".pbm")
            self.label007.configure(image=self.IDimg)
            self.RFIDNAME.set(manual_ATTENDANCE[1])
            self.RFIDDATE.set(manual_ATTENDANCE[2])
            self.RFIDTIME.set(str(manual_ATTENDANCE[3])+"\n(TIME IN)")
            self.RFIDTIMEOUT.set("")
            self.ONSITE.set("")
            self.ONSITEID.set("")
            self.ONSITEDATE.set("")
            self.ONSITETIME.set("")
            self.RFID.set("")


    def set_absent(self):
        global info_message
        global index_search
        
        if index_search <= 7:
            index_search+=1
            absent_RFID()
            self.RFIDNAME.set(info_message)
        else:
            self.load_Display()

    def activate_no_logout(self):
        global info_message
        update_RFIDNoLogout()
        self.RFIDNAME.set(info_message)

    def search_attendance(self):
        self.label002.configure(text="SEARCH ATTENDANCE")
        self.RFIDNAME.set("")
        self.RFIDDATE.set("")
        self.RFIDTIME.set("")   
        self.RFIDTIMEOUT.set("")
        self.ONSITE.set("")
        self.ONSITEID.set("")
        self.ONSITEDATE.set("")
        self.ONSITETIME.set("")
        self.RFID.set("")
        
        self.entry002.place_forget()#(x=10, y=200, width=780, height=80)
        self.label003.place_forget()#(x=10, y=300, width=780, height=40)
        self.label004.place_forget()#(x=10, y=360, width=390, height=60)
        self.label005.place_forget()#(x=390, y=360, width=390, height=80)
        self.label006.place_forget()#(x=390, y=440, width=390, height=80)
        self.label007.place_forget()#(x=390, y=440, width=80, height=80)
        self.btn007.place_forget()#(x=10, y=530, width=260, height=80)
        self.btn008.place_forget()#(x=270, y=530, width=260, height=80)
        self.btn009.place_forget()#(x=530, y=530, width=260, height=80)
        self.entry012.place(x=10, y=200, width=780, height=70)
        self.entry012.focus_set()
        self.entry013.place_forget()#(x=10, y=280, width=380, height=80)
        self.entry014.place_forget()#(x=410, y=280, width=380, height=80)
        self.entry015.place_forget()#(x=410, y=280, width=380, height=80)
        self.label015.place_forget()#(x=10, y=370, width=390, height=15)
        self.label016.place_forget()#(x=400, y=370, width=390, height=15)        
        self.btn017.place_forget()#(x=270, y=400, width=260, height=80)
        self.btn019.place(x=270, y=400, width=260, height=80)
        self.btn018.place(x=270, y=490, width=260, height=80)        

    def activate_logbook(self):
        self.label002.configure(text="LOG YOUR SCHEDULE")
        self.RFIDNAME.set("")
        self.RFIDDATE.set("")
        self.RFIDTIME.set("")   
        self.RFIDTIMEOUT.set("")
        self.ONSITE.set("")
        self.ONSITEID.set("")
        self.ONSITEDATE.set("")
        self.ONSITETIME.set("")
        self.RFID.set("")
        
        self.entry002.place_forget()#(x=10, y=200, width=780, height=80)
        self.label003.place_forget()#(x=10, y=300, width=780, height=40)
        self.label004.place_forget()#(x=10, y=360, width=390, height=60)
        self.label005.place_forget()#(x=390, y=360, width=390, height=80)
        self.label006.place_forget()#(x=390, y=440, width=390, height=80)
        self.label007.place_forget()#(x=390, y=440, width=80, height=80)
        self.btn007.place_forget()#(x=10, y=530, width=260, height=80)
        self.btn008.place_forget()#(x=270, y=530, width=260, height=80)
        self.btn009.place_forget()#(x=530, y=530, width=260, height=80)
        self.entry012.place(x=10, y=200, width=780, height=70)
        self.entry012.focus_set()
        self.entry013.place(x=10, y=280, width=380, height=80)
        self.entry014.place(x=400, y=280, width=190, height=80)
        self.entry015.place(x=600, y=280, width=190, height=80)
        self.label015.place(x=10, y=370, width=390, height=15)
        self.label016.place(x=400, y=370, width=390, height=15)        
        self.btn017.place(x=270, y=400, width=260, height=80)
        self.btn019.place_forget()#(x=270, y=400, width=260, height=80)
        self.btn018.place(x=270, y=490, width=260, height=80)

    def cancel_logbook(self):
        self.label002.configure(text="TAP YOUR ID")
        #self.RFIDNAME.set("")
        #self.RFIDDATE.set("")
        #self.RFIDTIME.set("")   
        #self.RFIDTIMEOUT.set("")
        #self.ONSITE.set("")
        #self.ONSITEID.set("")
        #self.ONSITEDATE.set("")
        #self.ONSITETIME.set("")
        #self.RFID.set("")

        #self.IDimg=tkinter.PhotoImage(file="")
        #self.label007.configure(image=self.IDimg)        

        self.entry002.place(x=10, y=200, width=780, height=80)
        self.entry002.focus_set()
        self.label003.place(x=10, y=300, width=780, height=40)
        self.label004.place(x=10, y=360, width=390, height=60)
        self.label005.place(x=390, y=360, width=390, height=80)
        self.label006.place(x=390, y=440, width=390, height=80)
        self.label007.place(x=10, y=440, width=390, height=80)
        self.btn007.place(x=10, y=530, width=260, height=80)
        self.btn008.place(x=270, y=530, width=260, height=80)
        self.btn009.place(x=530, y=530, width=260, height=80)
        self.entry012.place_forget()#(x=10, y=200, width=780, height=80)
        self.entry013.place_forget()#(x=10, y=280, width=390, height=80)
        self.entry014.place_forget()#(x=390, y=280, width=390, height=80)
        self.entry015.place_forget()#(x=390, y=280, width=390, height=80)
        self.label015.place_forget()#(x=10, y=360, width=390, height=15)
        self.label016.place_forget()#(x=400, y=360, width=390, height=15)
        self.btn017.place_forget()#(x=10, y=520, width=390, height=20)
        self.btn019.place_forget()#(x=270, y=400, width=260, height=80)
        self.btn018.place_forget()#(x=10, y=550, width=390, height=20)
        self.load_Display()

    def refresh(self):
        global get_name
        global get_date
        global get_time
        global find_rfid
        global check_RFID
        global check_ATTENDANCE
        global manual_ATTENDANCE
        global add_ATTENDANCE

        self.set_RFID()
        get_RFID()
        
        if str(self.RFID.get()) != "":
            if str(self.RFID.get()) != check_RFID:
                self.IDimg=tkinter.PhotoImage(file="")
                self.label007.configure(image=self.IDimg)
                self.RFIDNAME.set("INVALID ID. PLEASE TAP AGAIN")
                self.RFIDDATE.set("")
                self.RFIDTIME.set("")   
                self.RFIDTIMEOUT.set("")
                self.ONSITE.set("")
                self.ONSITEID.set("")
                self.ONSITEDATE.set("")
                self.ONSITETIME.set("")
                self.RFID.set("")

            else:                
                if add_ATTENDANCE == 1:
                    self.IDimg=tkinter.PhotoImage(file=r"C:\Users\SMARTQ\Downloads\trylng\winrfid08\\"+self.RFID.get()+".pbm")
                    self.label007.configure(image=self.IDimg)
                    self.RFIDNAME.set(get_name)
                    self.RFIDDATE.set(str(time.strftime('%b %d, %Y')))
                    self.RFIDTIME.set(str(time.strftime('%I:%M:%S %p'))+"\n(TIME IN)")
                    self.RFIDTIMEOUT.set("")
                    self.ONSITE.set("")
                    self.ONSITEID.set("")
                    self.ONSITEDATE.set("")
                    self.ONSITETIME.set("")
                    self.RFID.set("")
                    
                else:
                    self.IDimg=tkinter.PhotoImage(file=r"C:\Users\SMARTQ\Downloads\trylng\winrfid08\\"+self.RFID.get()+".pbm")
                    self.label007.configure(image=self.IDimg)
                    self.RFIDNAME.set(get_name)
                    self.RFIDDATE.set(str(time.strftime('%b %d, %Y')))
                    self.RFIDTIME.set(str(time.strftime('%I:%M:%S %p'))+"\n(TIME OUT)")
                    self.RFIDTIMEOUT.set(str(check_ATTENDANCE[2])+"\n(TIME IN)")
                    self.ONSITE.set("")
                    self.ONSITEID.set("")
                    self.ONSITEDATE.set("")
                    self.ONSITETIME.set("")
                    self.RFID.set("")

        
        if self.new_load != 1:
            load_RFID()
            if add_ATTENDANCE == 1:
                if str(manual_ATTENDANCE[0]) == "":
                    self.IDimg=tkinter.PhotoImage(file="")
                    self.RFIDNAME.set("")
                    self.RFIDDATE.set("")
                    self.RFIDTIME.set("")   
                    self.RFIDTIMEOUT.set("")
                    self.ONSITE.set("")
                    self.ONSITEID.set("")
                    self.ONSITEDATE.set("")
                    self.ONSITETIME.set("")
                    self.RFID.set("")                    
                else:
                    self.IDimg=tkinter.PhotoImage(file=r"C:\Users\SMARTQ\Downloads\trylng\winrfid08\\"+manual_ATTENDANCE[0]+".pbm")                
                    self.RFIDNAME.set(manual_ATTENDANCE[1])
                    self.RFIDDATE.set(manual_ATTENDANCE[2])
                    self.RFIDTIME.set(str(manual_ATTENDANCE[4])+"\n(TIME OUT)")
                    self.RFIDTIMEOUT.set(str(manual_ATTENDANCE[3])+"\n(TIME IN)")
                    self.ONSITE.set("")
                    self.ONSITEID.set("")
                    self.ONSITEDATE.set("")
                    self.ONSITETIME.set("")
                    self.RFID.set("")
                    
                self.label007.configure(image=self.IDimg)                    
                
            else:
                if str(manual_ATTENDANCE[0]) == "":
                    self.IDimg=tkinter.PhotoImage(file="")
                    self.RFIDNAME.set("")
                    self.RFIDDATE.set("")
                    self.RFIDTIME.set("")   
                    self.RFIDTIMEOUT.set("")
                    self.ONSITE.set("")
                    self.ONSITEID.set("")
                    self.ONSITEDATE.set("")
                    self.ONSITETIME.set("")
                    self.RFID.set("")                    
                else:
                    self.IDimg=tkinter.PhotoImage(file=r"C:\Users\SMARTQ\Downloads\trylng\winrfid08\\"+manual_ATTENDANCE[0]+".pbm")
                    self.RFIDNAME.set(manual_ATTENDANCE[1])
                    self.RFIDDATE.set(manual_ATTENDANCE[2])
                    self.RFIDTIME.set(str(manual_ATTENDANCE[3])+"\n(TIME IN)")
                    self.RFIDTIMEOUT.set("")
                    self.ONSITE.set("")
                    self.ONSITEID.set("")
                    self.ONSITEDATE.set("")
                    self.ONSITETIME.set("")
                    self.RFID.set("")                    

                self.label007.configure(image=self.IDimg)
            self.new_load=1
            
        #int(self.current_time) >= HHMMSS 
        if int(self.current_time) <= 163300 and int(self.current_time) >= 163000:
            self.set_absent()
                                    
        self.root.update()
        self.root.after(1000, self.refresh)
        
    def run(self):
        self.root=tkinter.Tk()
        self.root.title("Welcome to RFID System ver.2025-07-02092025")
        #self.root.resizable(0,0)
        self.root.geometry("800x650+0+0")        
        self.root.configure(background="#00A36C")
        #self.root.eval('tk::PlaceWindow . center')

        self.RFID=tkinter.StringVar()
        self.RFIDNAME=tkinter.StringVar()
        self.RFIDDATE=tkinter.StringVar()
        self.RFIDTIME=tkinter.StringVar()
        self.RFIDTIMEOUT=tkinter.StringVar()
        self.ONSITE=tkinter.StringVar()
        self.ONSITEID=tkinter.StringVar()
        self.ONSITEDATE=tkinter.StringVar()
        self.ONSITETIME=tkinter.StringVar()
        self.current_time=datetime.now().strftime("%H%M%S")

        self.A_Name=""
        self.A_Date=""
        self.A_Time=""
        self.A_TimeOut=""
        self.new_load=0

        self.btnimg=tkinter.PhotoImage(file=r"C:\Users\SMARTQ\Downloads\trylng\winrfid08\\btn.pbm")
        
        self.label000=tkinter.Label(self.root, text="SMARTQ RFID SYSTEM", font="Arial 25 bold", bg="#00A36C", fg="#98FB98")
        self.label000.place(x=10, y=10, width=780, height=40)        
        self.label001=tkinter.Label(self.root, text="REMINDER: For onsite service, click ONSITE SERVICE to time out.\nDon't forget to TIME OUT after office or during onsite service,\nbecause your attendance serves as your activity log.\nPlease don't change the IP address of this device: 192.168.1.233", font="Arial 10 bold", bg="#00A36C", fg="#FFFF00")
        self.label001.place(x=10, y=50, width=780, height=60)        
        self.label002=tkinter.Label(self.root, text="TAP YOUR ID", font="Arial 50 bold", bg="#00A36C", fg="#FFFFFF")
        self.label002.place(x=10, y=110, width=780, height=80)
        self.entry002=tkinter.Entry(self.root, textvariable=self.RFID, relief=tkinter.FLAT, justify=tkinter.CENTER, font="Arial 50 bold", bg="#00A36C", fg="#000000")
        self.entry002.place(x=10, y=200, width=780, height=80)
        self.entry002.focus_set()
        self.label003=tkinter.Label(self.root, textvariable=self.RFIDNAME, font="Arial 25 bold", bg="#00A36C", fg="#FFFFFF")
        self.label003.place(x=10, y=300, width=780, height=40)
        self.label004=tkinter.Label(self.root, textvariable=self.RFIDDATE, font="Arial 25 bold", bg="#00A36C", fg="#FFFFFF")
        self.label004.place(x=10, y=360, width=390, height=60)
        self.label005=tkinter.Label(self.root, textvariable=self.RFIDTIME, font="Arial 25 bold", bg="#00A36C", fg="#FFFFFF")
        self.label005.place(x=390, y=360, width=390, height=80)
        self.label006=tkinter.Label(self.root, textvariable=self.RFIDTIMEOUT, font="Arial 25 bold", bg="#00A36C", fg="#FFFFFF")
        self.label006.place(x=390, y=440, width=390, height=80)
        self.label007=tkinter.Label(self.root, font="Arial 25 bold", bg="#00A36C", fg="#FFFFFF")
        self.label007.place(x=10, y=440, width=390, height=80)        
        self.btn007=tkinter.Button(self.root, image=self.btnimg, compound=tkinter.CENTER, wraplength=200, bg="#00A36C", fg="#6f6d00", font="Arial 15 bold", underline=0, text="ONSITE SERVICE", highlightbackground="#00A36C", activeforeground="#d3d000", activebackground="#00A36C", bd=0, command=self.activate_logbook)
        self.btn007.place(x=10, y=530, width=260, height=80)
        self.btn008=tkinter.Button(self.root, image=self.btnimg, compound=tkinter.CENTER, wraplength=200, bg="#00A36C", fg="#6f6d00", font="Arial 15 bold", underline=0, text="MANUAL LOGOUT",highlightbackground="#00A36C", activeforeground="#d3d000", activebackground="#00A36C", bd=0, command=self.activate_no_logout)
        self.btn008.place(x=270, y=530, width=260, height=80)
        self.btn009=tkinter.Button(self.root, image=self.btnimg, compound=tkinter.CENTER, wraplength=200, bg="#00A36C", fg="#6f6d00", font="Arial 15 bold", underline=0, text="SEARCH ATTENDANCE",highlightbackground="#00A36C", activeforeground="#d3d000", activebackground="#00A36C", bd=0, command=self.search_attendance)
        self.btn009.place(x=530, y=530, width=260, height=80)
        self.entry012=tkinter.Entry(self.root, textvariable=self.ONSITEID, relief=tkinter.SOLID, justify=tkinter.CENTER, font="Arial 40 bold", bg="#00A36C", fg="#000000")
        self.entry012.place_forget()#(x=10, y=200, width=780, height=80)
        #self.entry012.focus_set()
        self.entry013=tkinter.Entry(self.root, textvariable=self.ONSITE, relief=tkinter.SOLID, justify=tkinter.CENTER, font="Arial 25 bold", bg="#00A36C", fg="#000000")
        self.entry013.place_forget()#(x=10, y=280, width=390, height=80)
        #self.entry012.focus_set()
        self.entry014=tkinter.Entry(self.root, textvariable=self.ONSITEDATE, relief=tkinter.SOLID, justify=tkinter.CENTER, font="Arial 25 bold", bg="#00A36C", fg="#000000")
        self.entry014.place_forget()#(x=390, y=280, width=390, height=80)
        #self.entry014.focus_set()
        self.entry015=tkinter.Entry(self.root, textvariable=self.ONSITETIME, relief=tkinter.SOLID, justify=tkinter.CENTER, font="Arial 25 bold", bg="#00A36C", fg="#000000")
        self.entry015.place_forget()#(x=390, y=280, width=390, height=80)
        #self.entry014.focus_set()        
        self.label015=tkinter.Label(self.root, text="SITE", font="Arial 15 bold", bg="#00A36C", fg="#FFFFFF")
        self.label015.place_forget()#(x=10, y=360, width=390, height=15)
        self.label016=tkinter.Label(self.root, text="SCHEDULE", font="Arial 15 bold", bg="#00A36C", fg="#FFFFFF")
        self.label016.place_forget()#(x=400, y=360, width=390, height=15)        
        self.btn017=tkinter.Button(self.root, image=self.btnimg, compound=tkinter.CENTER, wraplength=200, bg="#00A36C", fg="#6f6d00", font="Arial 15 bold", underline=0, text="SAVE SCHEDULE", highlightbackground="#00A36C", activeforeground="#d3d000", activebackground="#00A36C", bd=0,  command=self.save_logbook)
        self.btn017.place_forget()#(x=10, y=510, width=260, height=80)
        self.btn018=tkinter.Button(self.root, image=self.btnimg, compound=tkinter.CENTER, wraplength=200, bg="#00A36C", fg="#6f6d00", font="Arial 15 bold", underline=0, text="CANCEL", highlightbackground="#00A36C", activeforeground="#d3d000", activebackground="#00A36C", bd=0,  command=self.cancel_logbook)
        self.btn018.place_forget()#(x=10, y=600, width=260, height=80)
        self.btn019=tkinter.Button(self.root, image=self.btnimg, compound=tkinter.CENTER, wraplength=200, bg="#00A36C", fg="#6f6d00", font="Arial 15 bold", underline=0, text="START SEARCH", highlightbackground="#00A36C", activeforeground="#d3d000", activebackground="#00A36C", bd=0,  command=self.start_search)
        self.btn019.place_forget()#(x=10, y=600, width=260, height=80)
        self.btn020=tkinter.Button(self.root, bg="#00A36C", fg="#00A36C", highlightbackground="#00A36C", activeforeground="#00A36C", activebackground="#00A36C", bd=0,  command=self.set_absent)
        self.btn020.place(x=0, y=0, width=20, height=20)    
              
        
        
        self.root.after(1000,self.refresh)
        #self.root.overrideredirect(True)
        self.root.mainloop()

def get_RFID():
    global db
    global usr
    global psw
    global lib2
    global find_rfid
    global get_name
    global get_time
    global get_date
    global check_RFID
    global get_remarks
    global get_in_out
    global check_ATTENDANCE
    global manual_ATTENDANCE
    global add_ATTENDANCE

    try:
        con=fdb.connect(dsn=str(db), user=str(usr), password=str(psw), fb_library_name=str(lib2))
        cur=con.cursor()
        
        cur.execute("select SURNAME, FIRSTNAME, RFID from EMPLOYEES where RFID='"+str(find_rfid)+"'")
        for row in cur:            
            get_name=str(row[1])+" "+str(row[0])
            get_time=datetime.now().strftime("%H%M%S")
            get_date=datetime.now().strftime("%b %d, %Y")
            check_RFID=str(row[2])
            
            cur.execute("select * from ATTENDANCE where RFID='"+str(find_rfid)+"' and (IN_OUT NOT IN (0,5,9)) and LOGDATE=current_date")            
            row=cur.fetchone()
            print(row)  
            if row == None or row == "None":
                #TIME IN
                add_ATTENDANCE=1
                if int(get_time) <=82959 and int(get_time) >=43000:
                    get_remarks="IN"
                    get_in_out=1
                elif int(get_time) <=85959 and int(get_time) >=83000:
                    get_remarks="LATE"
                    get_in_out=2                
                elif int(get_time) <=135959 and int(get_time) >=90000:
                    get_remarks="HALFDAY"
                    get_in_out=3
                elif int(get_time) <=195959 and int(get_time) >=140000:
                    get_remarks="ABSENT"
                    get_in_out=9                      
                
                #Insert Attendance
                cur.execute("insert into ATTENDANCE (NAME,LOGDATE,LOGTIME,RFID,REMARKS,IN_OUT) values ('"+\
                            str(get_name)+"',current_date,current_time,'"+str(find_rfid)+"','"+\
                            str(get_remarks)+"',"+str(get_in_out)+")")
                con.commit()
                
            else:
                #Check Time In / Out
                check_ATTENDANCE=[row[0],str(row[1].strftime('%b %d, %Y')),str(row[2].strftime('%I:%M:%S %p')),row[3],row[4],row[5],row[6]]
                #print(check_ATTENDANCE)
                
                #Search the RFID to Onsite Schedule
                cur.execute("select * from LOGBOOK where RFID='"+str(find_rfid)+"' and SCHEDULEDATE=current_date and IN_OUT=25")            
                row=cur.fetchone()        
                if row == None or row == "None":
                    #TIME OUT / MULTIPLE TIME IN
                    add_ATTENDANCE=0
                    if int(check_ATTENDANCE[5]) != 9:
                        if int(get_time) <=92959 and int(get_time) >=43000:
                            get_remarks="IN"
                            get_in_out=1
                        elif int(get_time) <=155959 and int(get_time) >=93000:
                            get_remarks="HALFDAY"
                            get_in_out=7                
                        elif int(get_time) <=162959 and int(get_time) >=160000:
                            get_remarks="UNDERTIME"
                            get_in_out=8
                        elif int(get_time) <=195959 and int(get_time) >=163000:
                            get_remarks="OUT"
                            get_in_out=5
                        
                        #Insert Attendance
                        cur.execute("insert into ATTENDANCE (NAME,LOGDATE,LOGTIME,RFID,REMARKS,IN_OUT) values ('"+\
                                    str(get_name)+"',current_date,current_time,'"+str(find_rfid)+"','"+\
                                    str(get_remarks)+"',"+str(get_in_out)+")")
                        con.commit()
                        
                        if get_in_out != 1:
                            #Time Out
                            cur.execute("update ATTENDANCE set IN_OUT=0 where RFID='"+str(find_rfid)+"' and LOGDATE=current_date "+\
                                         "and TRACKID="+str(check_ATTENDANCE[6]))
                            con.commit()
                        else:
                            #Multiple Time In
                            cur.execute("delete from ATTENDANCE where RFID='"+str(find_rfid)+"' and LOGDATE=current_date "+\
                                         "and TRACKID="+str(check_ATTENDANCE[6]))
                            con.commit()
                                     
                else:
                    #TIME IN AGAIN
                    add_ATTENDANCE=1
                    if int(get_time) <=162959 and int(get_time) >=43000:
                        get_remarks="IN"
                        get_in_out=31
                    elif int(get_time) <=195959 and int(get_time) >=163000:
                        get_remarks="OUT"
                        get_in_out=5

                    #Insert Attendance
                    cur.execute("insert into ATTENDANCE (NAME,LOGDATE,LOGTIME,RFID,REMARKS,IN_OUT) values ('"+\
                                str(get_name)+"',current_date,current_time,'"+str(find_rfid)+"','"+\
                                str(get_remarks)+"',"+str(get_in_out)+")")
                    con.commit()

                    cur.execute("update ATTENDANCE set IN_OUT=5 where RFID='"+str(find_rfid)+"' and LOGDATE=current_date "+\
                                 "and IN_OUT=35")
                    con.commit()                    
                    
                    cur.execute("update LOGBOOK set IN_OUT=26 where RFID='"+str(find_rfid)+"' and SCHEDULEDATE=current_date "+\
                                 "and TRACKID="+str(row[9]))
                    con.commit()                    
                    
                con.commit()  
            con.commit()
        con.commit()
    except:
        """print("Not connected")"""
           
#Onsite Service
def manual_RFID():
    global db
    global usr
    global psw
    global lib2
    global find_rfid
    global get_name
    global get_date
    global get_time
    global check_RFID
    global check_ATTENDANCE
    global manual_ATTENDANCE
    global add_ATTENDANCE
    global info_message

    try:
        #print(find_rfid)
        con=fdb.connect(dsn=str(db), user=str(usr), password=str(psw), fb_library_name=str(lib2))
        cur=con.cursor()
        cur.execute("select SURNAME, FIRSTNAME, RFID from EMPLOYEES where (RFID='"+str(manual_ATTENDANCE[0])+"' or SURNAME='"+str(manual_ATTENDANCE[0]).upper()+"')")
        for row in cur:
            find_rfid=str(row[2])
            get_name=str(row[1])+" "+str(row[0])
            cur.execute("select * from ATTENDANCE where RFID='"+str(find_rfid)+"' and (IN_OUT NOT IN (0,5,9)) and LOGDATE='"+str(manual_ATTENDANCE[2])+"'")            
            row=cur.fetchone()
            print(row)            
            if row == None or row == "None":
                print("checked 1")
                cur.execute("insert into ATTENDANCE (NAME,LOGDATE,LOGTIME,RFID,REMARKS,IN_OUT) values ('"+\
                            str(get_name)+"','"+str(manual_ATTENDANCE[2])+"','"+str(manual_ATTENDANCE[3])+"','"+str(find_rfid)+"','ONSITE-"+str(manual_ATTENDANCE[1]).upper()+"',35)")
                con.commit()
                #add_schedule
                cur.execute("insert into LOGBOOK (NAME,SCHEDULESITE,SCHEDULEDATE,SCHEDULETIME,LOGDATE,LOGTIME,RFID,REMARKS,IN_OUT) values ('"+\
                            str(get_name)+"','"+str(manual_ATTENDANCE[1]).upper()+"','"+str(manual_ATTENDANCE[2])+"','"+str(manual_ATTENDANCE[3])+"',current_date,current_time,'"+str(find_rfid)+"','ONSITE',25)")
                con.commit()                      
              
            else:
                print("checked 2")
                cur.execute("insert into ATTENDANCE (NAME,LOGDATE,LOGTIME,RFID,REMARKS,IN_OUT) values ('"+\
                            str(get_name)+"',current_date,current_time,'"+str(find_rfid)+"','ONSITE-"+str(manual_ATTENDANCE[1]).upper()+"',35)")
                con.commit()
                #add_schedule
                cur.execute("insert into LOGBOOK (NAME,SCHEDULESITE,SCHEDULEDATE,SCHEDULETIME,LOGDATE,LOGTIME,RFID,REMARKS,IN_OUT) values ('"+\
                            str(get_name)+"','"+str(manual_ATTENDANCE[1]).upper()+"',current_date,current_time,current_date,current_time,'"+str(find_rfid)+"','ONSITE',25)")
                con.commit()                      
                
                #For TIME IN AGAIN                
                cur.execute("update ATTENDANCE set IN_OUT=0 where RFID='"+str(find_rfid)+"' and LOGDATE=current_date "+\
                                 "and TRACKID="+str(row[6]))
                con.commit()                    
            #info_message="Successfully logged!" 
            con.commit()
        con.commit()
        
        
    except:
        """print("Not connected")"""

def search_RFID():
    global db
    global usr
    global psw
    global lib2
    global find_rfid
    global get_name
    global get_date
    global get_time
    global check_RFID
    global check_ATTENDANCE
    global manual_ATTENDANCE
    global search_ATTENDANCE
    global add_ATTENDANCE
    global info_message
    global index_search

    try:
        #print(search_ATTENDANCE)
        info_message=""
        index_search=0
        
        con=fdb.connect(dsn=str(db), user=str(usr), password=str(psw), fb_library_name=str(lib2))
        cur=con.cursor()
        cur.execute("select NAME, LOGDATE, LOGTIME, REMARKS, (current_date-14), current_date from ATTENDANCE where (RFID='"+str(manual_ATTENDANCE[0])+\
                    "' or NAME like '%"+str(manual_ATTENDANCE[0]).upper()+"%') and (LOGDATE<=current_date and LOGDATE>=(current_date-14)) order by LOGDATE ASC")
        for row in cur:
            index_search+=1
            search_ATTENDANCE[index_search-1]=[index_search,row[0],str(row[1].strftime('%b %d, %Y')),str(row[2].strftime('%I:%M:%S %p')),row[3]]
            info_message+="NAME: "+str(search_ATTENDANCE[index_search-1][1])+\
                          "\tDATE: "+str(search_ATTENDANCE[index_search-1][2])+\
                          "\tTIME: "+str(search_ATTENDANCE[index_search-1][3])+\
                          "\tREMARKS: "+str(search_ATTENDANCE[index_search-1][4])+"\n"
            
            date1=str(row[4].strftime('%b %d, %Y'))
            date2=str(row[5].strftime('%b %d, %Y'))
        con.commit()
       
        messagebox.showinfo("ATTENDANCE FROM "+str(date1)+" - "+str(date2),info_message)
        
    except:
        """print("Not connected")"""        

def update_RFIDNoLogout():
    global db
    global usr
    global psw
    global lib2
    global cnt
    global ctr
    global find_rfid
    global get_name
    global get_date
    global get_time
    global check_RFID
    global check_ATTENDANCE
    global manual_ATTENDANCE
    global add_ATTENDANCE
    global info_message

    try:
        #print(find_rfid)
        con=fdb.connect(dsn=str(db), user=str(usr), password=str(psw), fb_library_name=str(lib2))
        cur=con.cursor()
        cur.execute("select * from ATTENDANCE where LOGDATE=current_date")            
        for row in cur:
            get_name=str(row[0])
            find_rfid=str(row[3])
            if int(row[5]) == 1 or int(row[5]) == 2:
                cur.execute("insert into ATTENDANCE (NAME,LOGDATE,LOGTIME,RFID,REMARKS,IN_OUT) values ('"+\
                            str(get_name)+"',current_date,current_time,'"+str(find_rfid)+"','NO TIME OUT',15)")                   
                con.commit()
                #8 - To login new                  
                cur.execute("update ATTENDANCE set IN_OUT=0 where RFID='"+str(find_rfid)+"' and LOGDATE=current_date "+\
                            "and TRACKID="+str(row[6]))
                con.commit()                
                info_message="ID No. "+str(row[3])+" is successfully updated!"
            else:
                info_message="No records found."
                    
                  
        con.commit()
    except:
        """print("Not connected")"""

def load_RFID():
    global db
    global usr
    global psw
    global lib2
    global cnt
    global ctr
    global find_rfid
    global get_name
    global get_date
    global get_time
    global check_RFID
    global check_ATTENDANCE
    global manual_ATTENDANCE
    global add_ATTENDANCE
    global info_message

    try:
        #print(find_rfid)
        con=fdb.connect(dsn=str(db), user=str(usr), password=str(psw), fb_library_name=str(lib2))
        cur=con.cursor()
        #cur.execute("select NAME,LOGDATE,LOGTIME,RFID from ATTENDANCE where (IN_OUT NOT IN (5,7,8,9)) and LOGDATE=current_date and TRACKID="+\
        #            "(select MAX(TRACKID) from ATTENDANCE where (IN_OUT NOT IN (5,7,8,9)) and LOGDATE=current_date)")
        
        cur.execute("select NAME,LOGDATE,LOGTIME,RFID from ATTENDANCE where (IN_OUT NOT IN (5,7,8,9)) and LOGDATE=current_date order by LOGTIME desc")
        for row in cur:
           
            manual_ATTENDANCE[0]=str(row[3])
            manual_ATTENDANCE[1]=str(row[0])
            manual_ATTENDANCE[2]=str(row[1].strftime('%b %d, %Y'))
            manual_ATTENDANCE[3]=str(row[2].strftime('%I:%M:%S %p'))
            
            cur.execute("select NAME,LOGDATE,LOGTIME,RFID from ATTENDANCE where RFID='"+str(row[3])+"' and (IN_OUT in (5,7,8)) and LOGDATE=current_date")
            row=cur.fetchone()
            if row:
                manual_ATTENDANCE[4]=str(row[2].strftime('%I:%M:%S %p'))
                add_ATTENDANCE=1
            else:
                add_ATTENDANCE=0

            #print(add_ATTENDANCE)
            con.commit()
            
            
        con.commit()
        #print(manual_ATTENDANCE)
        
        
    except:
        """print("Not connected")"""
      
def absent_RFID():
    global db
    global usr
    global psw
    global lib2
    global cnt
    global ctr
    global find_rfid
    global get_name
    global get_date
    global get_time
    global check_RFID
    global check_ATTENDANCE
    global manual_ATTENDANCE
    global add_ATTENDANCE
    global info_message
    global index_search

    try:
        #print(find_rfid)
        con=fdb.connect(dsn=str(db), user=str(usr), password=str(psw), fb_library_name=str(lib2))
        cur=con.cursor()

        #print(index_search)
        cur.execute("select SURNAME, FIRSTNAME, RFID, CONTROLNO from EMPLOYEES where CONTROLNO="+str(index_search))
        for row in cur:            
            get_name=str(row[1])+" "+str(row[0])
            find_rfid=str(row[2])
            
            cur.execute("select * from ATTENDANCE where RFID='"+str(find_rfid)+"' and LOGDATE=current_date")            
            row=cur.fetchone()           
            if row == None or row == "None":
                cur.execute("insert into ATTENDANCE (NAME,LOGDATE,LOGTIME,RFID,REMARKS,IN_OUT) values ('"+\
                            str(get_name)+"',current_date,'00:00:00','"+str(find_rfid)+"','ABSENT',9)")
                con.commit()
                info_message=str(get_name)+" is absent today"
            else:
                
                if index_search == 7:
                    info_message="No absent found today"
                else:
                    info_message=""
                    
                    #index_search=0
                    
            con.commit()
        con.commit()
        
        
    except:
        """print("Not connected")"""

def main():
    global Window
    global db
    global usr
    global psw
    global lib2
    global cnt
    global ctr
    global find_rfid
    global get_name
    global get_date
    global get_time
    global get_remarks
    global get_in_out
    global check_RFID
    global check_ATTENDANCE
    global manual_ATTENDANCE
    global search_ATTENDANCE
    global add_ATTENDANCE
    global info_message
    global index_search

    #db="192.168.1.191:C:\RFID\WINRFID001.FDB"
    try:
        # Use raw string to avoid \R warnings
        db = r"C:\Users\SMARTQ\Downloads\trylng\winrfid08\WINRFID001.FDB"
    except:
        # Use raw string to avoid \R warnings
        db = r"C:\Users\SMARTQ\Downloads\trylng\winrfid08\WINRFID001.FDB"
    usr="SYSDBA"
    psw="masterkey"
    try:
        lib2=r"C:\smartq\Firebird-5.0.3.1683-0-windows-x64\fbclient.dll"
    except:
        lib2=r"C:\smartq\Firebird-5.0.3.1683-0-windows-x64\fbclient.dll"
    find_rfid=""
    get_name=""
    get_date=""
    get_time=""
    get_remarks=""
    get_in_out=0    
    check_RFID=""
    check_ATTENDANCE=['' for x in range(7)]
    manual_ATTENDANCE=['' for x in range(10)]
    search_ATTENDANCE=[['' for x in range(4)] for x in range(50)]
    index_search=0
    add_ATTENDANCE=0

    info_message=""
    
    Window = MyTkApp()

main()

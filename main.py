# -*- coding: utf-8 -*-

# TODO: 多学生选择
import os
os.chdir(os.path.dirname(__file__))
print("当前路径："+os.getcwd())
import schedule
import threading
from init import *
from login import *
from funcs import *
from stu import *
import msg as msg_module
from upload import *
from yunban import *

account=acc()
student=stu(account)
stu_msg=msg_module.msg(account,student)

def upload_file(acc_obj, file, type="image/png"):
    up=Upload(acc_obj)
    up.upload(file=file,type=type)
    return up.downloadUrl

def send_msg(stu_msg_obj, send: str):
    try:
        # TODO: 超时处理
        print(send)
        stu_msg_obj.send(send[:199],1)
    except:
        log="[ERROR] 发送失败"
        logw(log)

def send_audio(file):
    stu_msg.send(os.path.basename(file),1)
    url=upload_file(account, file)
    stu_msg.send('',3,url,666)

def scheduled_fetch_messages():
    try:
        messages_data = stu_msg.get_messages_data(1)
        content = msg_module.msg.get_content_from_messages(messages_data, 1)
        msg_id = msg_module.msg.get_id_from_messages(messages_data, 1)
        
        logw(f"[SCHEDULED] Fetched message ID: {msg_id}, Content: {content}")
        print(datenow() + "[SCHEDULED] Message fetched: " + content)
        
        msg_module.process_message(content, stu_msg)
    except Exception as err:
        log="[ERROR] 定时获取消息失败: " + str(err)
        logw(log)
        print(log)

def run_schedule():
    while True:
        schedule.run_pending()
        time.sleep(1)

def main():
    schedule.every(30).minutes.do(scheduled_fetch_messages)
    
    schedule_thread = threading.Thread(target=run_schedule)
    schedule_thread.daemon = True
    schedule_thread.start()
    
    last_msg = ' '
    msg_id=0
    get_id=0
    while True:
        time.sleep(1)
        try:
            get_id=stu_msg.get_id(1)
        except Exception as err:
            log="[ERROR] 获取消息ID失败: " + str(err)
            logw(log)
        if msg_id != get_id:
            try:
                last_msg=stu_msg.get_content(1)
                msg_id=get_id
            except Exception as err:
                log="[ERROR] 消息获取失败"
                logw(log)
            logw(last_msg)
            print(datenow()+last_msg)
        else:
            last_msg=" "
        if last_msg == '':
            last_msg = ' '
        if last_msg[0] == "/":
            command = last_msg[1:]
            args=command.split(' ')
            if args[0] == "getpass":
                send_msg(stu_msg,str(getpass(account,student.schoolUid,args[1],args[2])))
            elif args[0] == "发送音乐":
                if os.path.exists("music")==False:
                    os.mkdir("music")
                filelist=os.listdir("music")
                for file in filelist:
                    send_audio("music/"+file)
            else:
                send_msg(stu_msg,os.popen(command).read())

if __name__ == "__main__":
    main()
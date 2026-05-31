import tkinter
from tkinter.filedialog import askopenfilenames

from service import MusicService

class PlayerWindows:

    def __init__(self):

        top = tkinter.Tk()
        # 增加按钮
        btn1 = tkinter.Button(top, text='播放')
        btn2 = tkinter.Button(top, text='导入音乐')
        btn3 = tkinter.Button(top, text='删除音乐')
        # 指定位置
        btn1.grid(row=0, column=0, padx=0, pady=10)
        btn2.grid(row=0, column=2, padx=2, pady=10)
        btn3.grid(row=0, column=4, padx=4, pady=10)
        # 增加播放列表
        self.listbox = tkinter.Listbox(top)
        self.listbox.grid(row=2, column=0, columnspan=25,
                     padx=10, pady=10)
        #获取列表
        self.load_music()

        #设置btn2的事件处理函数
        btn2.bind('<ButtonRelease-1>', self.import_music)
        btn1.bind('<ButtonRelease-1>', self.play_music)
        btn3.bind('<ButtonRelease-1>', self.delete_music)

        # 消息循环
        top.mainloop()

    def import_music(self, event):
        # print("导入音乐")
        #弹出文件选择框
        filename = askopenfilenames(filetypes=[('mp3','.mp3'),('flac','.flac')])
        #调用功能
        ms.add_music(filename)

    def load_music(self):
        m_list = ms.find_user_music()
        for m in m_list:
            #清空列表
            self.listbox.delete(0, tkinter.END)
            #重新加载
            self.listbox.insert(0, m[0])

    def play_music(self, event):
        #获取列表中选中的音乐
        index = self.listbox.curselection()
        #根据索引获取id
        music_name = self.listbox.get(index)
        print(music_name)
        #将音乐名称传递给服务器
        ms.play_music(music_name)

    def delete_music(self, event):
        #删除用户指定的功能
        index = self.listbox.curselection()
        #根据索引获取id
        music_name = self.listbox.get(index)
        print(music_name)
        #将音乐名称传递给服务器
        ms.delete_music(music_name)
        #重新加载
        self.load_music()


if __name__ == '__main__':
    username = input('请输入用户名：')
    password = input('请输入密码：')
    #创建服务对象
    ms = MusicService()
    #调用登录功能判断
    if ms.login(username, password):
        pw = PlayerWindows()
    else:
        print("登录失败")

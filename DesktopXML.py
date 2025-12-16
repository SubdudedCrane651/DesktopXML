import xml.etree.ElementTree as gfg 
from bs4 import BeautifulSoup
import os,sys
import json
from pathlib import Path
import subprocess
from PyQt5.QtWidgets import QApplication,QFileDialog,QPlainTextEdit,QMainWindow
from DesktopXMLfrm import Ui_Form
from PySide6.QtWidgets import QApplication, QMainWindow,QFileDialog,QLineEdit,QComboBox
#sudo apt-get install libxcb-cursor0
  
# Folder Path
#path = "/home/richard/Documents/sambashare/DesktopBackground/"

os.system('clear')

global dirname
dirname=""
#dirname= input("Enter Directory: ")
global theme
theme=""
global path
path=""
#theme = input("Enter Theme name :")
global home
home=""

images={}
count=0

# Opening JSON file
f = open('DesktopBackgroundXML.json',)
 
# returns JSON object as
# a dictionary
data = json.load(f)

path = data['path']
home = data["home"]

def UnZipTheme(filename,path):
   
    global images
    images={}
    count=0
    global theme
    dirname=filename
    theme=filename
    # Change the directory
    os.chdir(path)

    try:
        os.makedirs(filename)
    except:
       pass

    # with ZipFile(path+filename+".zip", 'r') as zObject:

    #     zObject.extractall(path=path+filename)
    #     zObject.close()

    subprocess.run("cabextract -F DesktopBackground/*.* -d "+path+filename+" "+path+filename+".*",shell=True)

    path=path+filename+"/"

    files = os.listdir(path+"DesktopBackground/")

    # for file_name in files:
    #     shutil.copy2(path+"DesktopBackground/"+file_name, path+file_name)

    subprocess.run("cp "+path+"DesktopBackground/*.* "+path,shell=True)
    subprocess.run("rm -R "+path+"DesktopBackground/",shell=True)

    os.chdir(path)

    for file in os.listdir():
        images[count]=file
        count=count+1

    os.chdir(path)        

    GenerateXML("Desktop.xml",images,path)

def dialog(self):
    global path
    #path = "/home/richard/Documents/TP-LINK512/DesktopBackground/"
    os.chdir(path)
    file , check = QFileDialog.getOpenFileName(None, "QFileDialog.getOpenFileName()",
                                               "", "Themepack Files (*.*pack);;Deskthemepack Files (*.desk*")
    if check:
        #print(os.path.basename(file).split('/')[-1])
        filestem=Path(file).stem
        self.lineEdit.setText(filestem)
        print(Path(file).name)
        UnZipTheme(filestem,path) 

def GenerateXML(fileName,images,path) :
    count=0  
    root = gfg.Element("background")

    for image in images:  
        m1 = gfg.Element("static")
        root.append (m1)
        
        b1 = gfg.SubElement(m1, "duration")
        b1.text = "60.0"
        b2 = gfg.SubElement(m1, "file")
        b2.text = path+images[count]
        
        m2 = gfg.Element("transition")
        root.append (m2)
        
        c1 = gfg.SubElement(m2, "duration")
        c1.text = ".5"
        c2 = gfg.SubElement(m2, "from")
        c2.text = path+images[count]
        c3 = gfg.SubElement(m2, "to")
        test=len(images)
        if count < len(images)-1:
           c3.text= path+images[count+1]
        else:
           c3.text= path+images[count] 
        count=count+1    
         
    tree = gfg.ElementTree(root)

    with open (path+fileName, "wb") as files:
        tree.write(files)

    with open(path+'Desktop.xml', 'r') as f:
        data = f.read()

    # Passing the data of the xml
    # file to the xml parser of
    # beautifulsoup
    bs_data = BeautifulSoup(data, 'xml')
    
    # A loop for replacing the value
    # of attribute `test` to WHAT !!
    # The tag is found by the clause
    # `bs_data.find_all('child', {'name':'Frank'})`
    #for tag in bs_data.find_all('child', {'name':'Frank'}):
    #    tag['test'] = "WHAT !!"
    
    
    # Output the contents of the
    # modified xml file
    file=bs_data.prettify()
    print(file)
    #data = "<?xml version=""1.0"" encoding=""utf-8""?>"+data
    #/home/richard/.local/share/backgrounds/Desktop.xml
    with open (path+"Desktop.xml", "w") as files:
            files.write(data)

    file2='<?xml version="1.0" encoding="UTF-8"?>'+"\n"
    file2+='<!DOCTYPE wallpapers SYSTEM "gnome-wp-list.dtd">'+"\n"
    file2+="<wallpapers>"+"\n"
    file2+='  <wallpaper deleted="false">'+"\n"
    file2+="    <name>Richard's slideshow</name>"+"\n"
    file2+="    <filename>"+path+"Desktop.xml</filename>"+"\n"
    #zoom,fill,span,center,scale,title
    file2+="    <options>zoom</options>"+"\n"
    file2+="    <pcolor>#2c001e</pcolor>"+"\n"
    file2+="    <scolor>#2c001e</scolor>"+"\n"
    file2+="    <shade_type>solid</shade_type>"+"\n"
    file2+="  </wallpaper>"+"\n"
    file2+="</wallpapers>"

    global home

    with open (home+".local/share/gnome-background-properties/"+theme+".xml", "w") as files:
        files.write(file2)

    subprocess.run("ls "+home+".local/share/gnome-background-properties/",shell=True)    

class AppsMainWindow(QMainWindow, Ui_Form):
    def __init__(self):
        super(AppsMainWindow, self).__init__()
        self.setupUi(self)
        self.pushButton.clicked.connect(self.btnStart_Clicked)

    def btnStart_Clicked(self):
        directory=self.lineEdit.text()
        #UnZipTheme(directory)
        dialog(self)

if __name__=="__main__":
    app = QApplication(sys.argv)

window=AppsMainWindow()
window.setWindowTitle("DesktopXML")
window.show()
sys.exit(app.exec())          
import xml.etree.ElementTree as gfg 
from bs4 import BeautifulSoup
from zipfile import ZipFile
import os,sys
from PyQt5.QtWidgets import QApplication,QFileDialog,QPlainTextEdit
from DesktopXMLfrm import Ui_Form
from PySide6.QtWidgets import QApplication, QMainWindow,QFileDialog,QLineEdit,QComboBox
  
# Folder Path
global path
path=""

def UnZipTheme(filename):
    global path
    path = "C:\\Users\\rchrd\\Documents\\Python\\DesktopBackground\\"

    global images
    images={}
    count=0

    # Change the directory
    os.chdir(path)

    try:
        os.makedirs(filename)
    except:
       pass

    with ZipFile(path+filename+".zip", 'r') as zObject:

        zObject.extractall(path=path+filename)
        zObject.close()

    path=path+filename
       
    os.chdir(path+"\\DesktopBackground\\")

    for file in os.listdir():
        images[count]=file
        count=count+1

    os.chdir(path)        

    GenerateXML("Desktop.xml",images)        

def GenerateXML(fileName,images) :
    global path
    count=0  
    root = gfg.Element("background")

    for image in images:  
        m1 = gfg.Element("static")
        root.append (m1)
        
        b1 = gfg.SubElement(m1, "duration")
        b1.text = "60.0"
        b2 = gfg.SubElement(m1, "file")
        b2.text = path+"//DesktopBackground//"+images[count]
        
        m2 = gfg.Element("tranition")
        root.append (m2)
        
        c1 = gfg.SubElement(m2, "duration")
        c1.text = ".5"
        c2 = gfg.SubElement(m2, "from")
        c2.text = path+"//DesktopBackground//"+images[count]
        c3 = gfg.SubElement(m2, "to")
        test=len(images)
        if count < len(images)-1:
           c3.text= path+"//DesktopBackground//"+images[count+1]
        else:
           c3.text= path+"//DesktopBackground//"+images[count] 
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

    with open ("Desktop.xml", "w") as files:
            files.write(file)

    file2="<?xml version=""1.0"" encoding=""UTF-8""?>"
    file2+="<!DOCTYPE wallpapers SYSTEM ""gnome-wp-list.dtd"">"
    file2+="<wallpapers>"
    file2+="  <wallpaper>"
    file2+="    <name>Richard's slideshow</name>"
    file2+="    <filename>"+path+"Desktop.xml</filename>"
    file2+="    <options>zoom</options>"
    file2+="    <pcolor>#2c001e</pcolor>"
    file2+="    <scolor>#2c001e</scolor>"
    file2+="    <shade_type>solid</shade_type>"
    file2+="  </wallpaper>"
    file2+="</wallpapers>"

class AppsMainWindow(QMainWindow, Ui_Form):
    def __init__(self):
        super(AppsMainWindow, self).__init__()
        self.setupUi(self)
        self.pushButton.clicked.connect(self.btnStart_Clicked)


    def btnStart_Clicked(self):
        directory=self.lineEdit.text()
        UnZipTheme(directory)

if __name__=="__main__":
    app = QApplication(sys.argv)

window=AppsMainWindow()
window.setWindowTitle("DesktopXML")
window.show()
sys.exit(app.exec())            
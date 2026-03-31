import os
from collections import Counter
import xml.etree.ElementTree as ET
import struct
from enum import nonmember


class GenericFile:
    def get_path(self):
        raise NotImplementedError("tre sa implementez in subclase aceasta metoda")

    def get_freq(self):
        raise NotImplementedError("tre sa implementez in subclase aceasta metoda")

class TextASCII(GenericFile):

    def __init__(self,path):
        self.path_absolut=os.path.abspath(path)
        self.frecvente={}

    def get_path(self):
        return self.path_absolut

    def get_freq(self):
        with open(self.path_absolut, 'r', encoding="ascii",errors="ignore") as f:
            continut=f.read()
            self.frecvente=dict(Counter(continut))

        return self.frecvente

class TextUNICODE(GenericFile):
    def __init__(self,path):
        self.path_absolut=os.path.abspath(path)
        self.frecvente={}

    def get_path(self):
        return self.path_absolut

    def get_freq(self):
        with open(self.path_absolut, 'r', encoding="utf-16",errors="ignore") as f:
            continut=f.read()
            self.frecvente=dict(Counter(continut))
        return self.frecvente

class Binary(GenericFile):
    def __init__(self,path):
        self.path_absolut=os.path.abspath(path)
        self.frecvente={}

    def get_path(self):
        return self.path_absolut

    def get_freq(self):
        with open(self.path_absolut, 'rb') as f:
            continut=f.read()
            self.frecvente=dict(Counter(continut))


class XMLFile(TextASCII):
    def __init__(self,path):
        super().__init__(path)
        self.first_tag=""

    def get_first_tag(self):
        tree=ET.parse(self.path_absolut)
        self.first_tag=tree.getroot().tag
        return self.first_tag

class BMP(Binary):
    def __init__(self,path):
        super().__init__(path)
        self.width=0
        self.height=0
        self.bpp=0

    def show_info(self):
        with open(self.path_absolut, 'rb') as f:
            f.seek(18)
            self.width=struct.unpack('<I', f.read(4))[0]
            self.height=struct.unpack('<I', f.read(4))[0]
            f.seek(28)
            self.bpp=struct.unpack('<H', f.read(2))[0]
        print(f"imagine: {self.width}x{self.height}, biti per pixel: {self.bpp}")



def detectie(path):

    with(open(file_path, 'rb')) as f:
        continut = f.read()

    if not continut:
        return None

    counter=Counter(continut)
    total=len(continut)
    if (counter[0]/total)>=3/10:
        return TextUNICODE(path)        # e format UNICODE

    sumaAscii=0
    for i in range (32,127):
        sumaAscii+=counter[i]

    sumaAscii+=counter[9]
    sumaAscii+=counter[10]
    sumaAscii+=counter[13]

    if (sumaAscii/total)>=8/10:
        if continut.strip().startswith(b'<'):
            return XMLFile(path)                # e format XML

        return TextASCII(path)                # e format ASCII normal



    if (len(counter)/256)>=7/10:
        if continut.startswith(b'BM'):
            return BMP(path)
        return Binary(path)

    return Binary(path)

if __name__ == '__main__':
    ROOT_DIR = os.path.dirname(os.path.abspath("teste"))

    xml=[]
    unicode=[]
    bmp=[]

    for root, subdirs, files in os.walk(ROOT_DIR):
        subdirs[:] = [d for d in subdirs if not d.startswith('.')]
        for file in files:
            file_path = os.path.join(root, file)

            obiect=detectie(file_path)

            if isinstance(obiect,XMLFile):
                xml.append(obiect)
            elif isinstance(obiect,TextUNICODE):
                unicode.append(obiect)
            elif isinstance(obiect,BMP):
                bmp.append(obiect)

    print("DATE XML URI:\n\n")
    for f in xml:
        print(f"cale:{f.get_path()}\n")

    print("\nDATE UNICODE URI:\n")
    for f in unicode:
        print(f"cale:{f.get_path()}\n")

    print("\nDATE BMP URI:\n")
    for f in bmp:
        print(f"__cale:{f.get_path()}\n")
        f.show_info()

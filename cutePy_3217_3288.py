import sys
import os

#Onomatepwnumo: Gewrgios Didaskalou AM: 3217 Username: cse63217
#Onomatepwnumo: Marios Mpellos AM: 3288 Username: cse63288

#lektikos analitis

alfabito =['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
arithmoi=['0','1','2','3','4','5','6','7','8','9']

#Eisagwgi .cpy arxeiou

file= open(sys.argv[1],'r',encoding='utf8')

#Eidi xaraktirwn

arithmos=0
grammas=1
afairesi=2
prosthesi=3
ison=4
pollaplasiasmos=5
diairesi=6
paranomo_sumbolo=7
mikrotero=8
megalutero=9
anwkatw_teleia=10
koma=11
erwtimatiko=12
anoigma_parenthesis=13
kleisimo_parenthesis=14
anoigma_agkilis=15
kleisimo_agkilis=16
anoigma_block=17
kleisimo_block=18
leukos_xarakthras=19
epomeni_grammi= 20
katw_paula=21
diaisi=22
dollario=23
eisagwgika=24
telos_arxeiou=25
thaumastiko=26

#Eidi katastasewn

katastasi_start=0
katastasi_diairesi=1
katastasi_arithmos=2
katastasi_ison=3
katastasi_megalutero=4
katastasi_mikrotero=5
katastasi_gramma=6
katastasi_kleinei_diaisi=7
katastasi_diaisi=8
katastasi_sxolia=9
katastasi_thaumastiko=10

#Lektikes monades

arithmos_tk=150
leksi_tk=151
mikrotero_tk=152
megalutero_tk=153
anathesi_tk=154
ison_tk=155
telos_arxeiou_tk=156
koma_tk=157
erwtimatiko_tk=158
prosthesi_tk=159
afairesi_tk=160
pollaplasiasmos_tk=161
diairesi_tk=162
anoigma_block_tk=163
kleisimo_block_tk=164
anoigma_parenthesis_tk=165
kleisimo_parenthesis_tk=166
anoigma_agkilis_tk=167
kleisimo_agkilis_tk=168
mikrotero_i_iso_tk=169
megalutero_i_iso_tk=170
anwkatw_teleia_tk=171
diaforo_tk=172
eisagwgika_tk=173
diaisi_tk=174


#DESMEUMENES LEKSEIS PROGRAMMATOS

desmeumenes_lexeis=['__name__','__main__','def' ,'#declare','input','print','int','and','or','not','if','else','while','return']
                                                                     
name_tk=200
main_tk=201
def_tk=202
declare_tk=203
input_tk=204
print_tk=205
int_tk=206
and_tk=207
or_tk=208
not_tk=209
if_tk=210
else_tk=211
while_tk=212
return_tk=213

#Eidi sfalmatwn

sfalma_paranomo_sumbolo=-1
sfalma_gramma_meta_apo_psifio=-2
sfalma_arithmos_ektos_oriwn=-3
sfalma_megali_leksi=-4
sfalma_sxolia_meta_apo_telos_arxeiou=-5
sfalma_dollario_mono_tou=-6
sfalma_slash_mono_tou=-7
sfalma_aristero_aggkistro_mono_tou=-8
sfalma_deksi_agkistro_mono_tou=-9
sfalma_leksi_ksekina_me_katw_paula=-10
sfalma_diaisi_moni_tis=-11
sfalma_thaumastiko_mono_tou=-12

pinakas_metavasewn=[
    #katastasi_start
        [katastasi_arithmos,katastasi_gramma,afairesi_tk,prosthesi_tk,katastasi_ison,pollaplasiasmos_tk,katastasi_diairesi,sfalma_paranomo_sumbolo,katastasi_mikrotero,katastasi_megalutero,anwkatw_teleia_tk,koma_tk,
        erwtimatiko_tk,anoigma_parenthesis_tk,kleisimo_parenthesis_tk,anoigma_agkilis_tk,kleisimo_agkilis_tk,sfalma_aristero_aggkistro_mono_tou,sfalma_deksi_agkistro_mono_tou,katastasi_start,katastasi_start,katastasi_gramma,
        katastasi_diaisi,sfalma_dollario_mono_tou,eisagwgika_tk,telos_arxeiou_tk,katastasi_thaumastiko],
        
    #katastasi_diairesi
        [sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,diairesi_tk,sfalma_paranomo_sumbolo,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,
        sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou,sfalma_slash_mono_tou],
        
    #katastasi_arithmos
        [katastasi_arithmos,sfalma_gramma_meta_apo_psifio,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,sfalma_paranomo_sumbolo,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk,arithmos_tk],

    #katastasi_ison
        [anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,ison_tk,anathesi_tk,anathesi_tk,sfalma_paranomo_sumbolo,anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,
        anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk,anathesi_tk],

    #katastasi_megalutero
        [megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_i_iso_tk,megalutero_tk,megalutero_tk,sfalma_paranomo_sumbolo,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,
        megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk,megalutero_tk],

     #katastasi_mikrotero
        [mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_i_iso_tk,mikrotero_tk,mikrotero_tk,sfalma_paranomo_sumbolo,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,
        mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk,mikrotero_tk],

     #katastasi_gramma
        [katastasi_gramma,katastasi_gramma,leksi_tk,leksi_tk,leksi_tk,leksi_tk,leksi_tk,sfalma_paranomo_sumbolo,leksi_tk,leksi_tk,leksi_tk,leksi_tk,leksi_tk,leksi_tk,leksi_tk,leksi_tk,leksi_tk,leksi_tk,leksi_tk,leksi_tk,leksi_tk,katastasi_gramma,
        leksi_tk,leksi_tk,leksi_tk,leksi_tk,leksi_tk],

     #katastasi_kleinei_diaisi
        [katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,
        katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_kleinei_diaisi,katastasi_start,katastasi_sxolia,sfalma_sxolia_meta_apo_telos_arxeiou,katastasi_sxolia],

     #katastasi_diaisi
        [sfalma_diaisi_moni_tis,katastasi_gramma,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_paranomo_sumbolo,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,
        anoigma_block_tk,kleisimo_block_tk,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,katastasi_sxolia,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis,sfalma_diaisi_moni_tis],

     #katastasi_sxolia
        [katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,
        katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_sxolia,katastasi_kleinei_diaisi,katastasi_sxolia,katastasi_sxolia,sfalma_sxolia_meta_apo_telos_arxeiou,katastasi_sxolia],

    #katastasi_thaumastiko
        [sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,diaforo_tk,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_paranomo_sumbolo,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,
        sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou,sfalma_thaumastiko_mono_tou]

        ]

grammi=1

def lex():
        global grammi
        diabasmeni_leksi=''
        twrini_katastasi= katastasi_start 
        
        grammicounter= grammi
        apotelesma_lektikou=[] 
        while(twrini_katastasi>=0 and twrini_katastasi<=10):
                char = file.read(1)  
                
                # periptoseis xaraktiron
                if (char in arithmoi):
                        char_tk = arithmos
                elif (char in alfabito):
                        char_tk = grammas
                elif (char == '-'):
                        char_tk = afairesi
                elif (char == '+'):
                        char_tk = prosthesi 
                elif(char == '='):
                        char_tk = ison
                elif (char == '*'):
                        char_tk = pollaplasiasmos
                elif (char == '/'):
                        char_tk = diairesi
                elif (char == '<'):
                        char_tk = mikrotero
                elif (char == '>'):
                        char_tk = megalutero  
                elif (char == ':'):
                        char_tk = anwkatw_teleia
                elif (char == ','):
                        char_tk = koma
                elif (char == ';'):
                        char_tk = erwtimatiko
                elif (char == '('):
                        char_tk = anoigma_parenthesis
                elif (char == ')'):
                        char_tk = kleisimo_parenthesis
                elif (char == '['):
                        char_tk = anoigma_agkilis
                elif (char == ']'):
                        char_tk = kleisimo_agkilis
                elif (char == '{'):
                        char_tk = anoigma_block
                elif (char == '}'):
                        char_tk = kleisimo_block
                elif (char == ' '):
                        char_tk = leukos_xarakthras
                elif (char == '\t'):
                        char_tk = leukos_xarakthras                        
                elif (char == '\n'):
                        grammicounter=grammicounter+1
                        char_tk = epomeni_grammi
                elif (char == '_'):
                        char_tk = katw_paula
                elif (char == '#'):
                        char_tk = diaisi
                elif (char == '$'):
                        char_tk = dollario
                elif (char == '"'):
                        char_tk = eisagwgika
                elif (char == ''): 
                        char_tk = telos_arxeiou
                elif(char == '!'):
                        char_tk = thaumastiko
                else:
                        char_tk = paranomo_sumbolo
 
                twrini_katastasi=pinakas_metavasewn[twrini_katastasi][char_tk]  
                
                if(len(diabasmeni_leksi)<30): 
                        if(twrini_katastasi!=katastasi_start and twrini_katastasi!=katastasi_sxolia and twrini_katastasi!=katastasi_kleinei_diaisi):
                              diabasmeni_leksi+=char 
                        else:
                              diabasmeni_leksi=''

                else:
                        twrini_katastasi=sfalma_megali_leksi

        if(twrini_katastasi==leksi_tk or twrini_katastasi==arithmos_tk or twrini_katastasi==mikrotero_tk or twrini_katastasi==megalutero_tk or twrini_katastasi==anathesi_tk):
                if (char == '\n'):
                        grammicounter -= 1
                char=file.seek(file.tell()-1,0)  

                diabasmeni_leksi = diabasmeni_leksi[:-1]        

        if(twrini_katastasi==leksi_tk):
                if(diabasmeni_leksi in desmeumenes_lexeis): 
                        if(diabasmeni_leksi=='def'):
                                twrini_katastasi=def_tk
                        elif(diabasmeni_leksi=='#declare'):
                                twrini_katastasi=declare_tk
                        elif (diabasmeni_leksi == 'if'):
                                twrini_katastasi = if_tk
                        elif (diabasmeni_leksi == 'else'):
                                twrini_katastasi = else_tk
                        elif (diabasmeni_leksi == 'while'):
                                twrini_katastasi = while_tk
                        elif (diabasmeni_leksi == 'and'):
                                twrini_katastasi = and_tk
                        elif (diabasmeni_leksi == 'or'):
                                twrini_katastasi = or_tk
                        elif (diabasmeni_leksi == 'not'):
                                twrini_katastasi = not_tk
                        elif (diabasmeni_leksi == 'input'):
                                twrini_katastasi = input_tk
                        elif (diabasmeni_leksi == 'int'):
                                twrini_katastasi = int_tk
                        elif (diabasmeni_leksi == 'print'):
                                twrini_katastasi = print_tk
                        elif (diabasmeni_leksi == 'return'):
                                twrini_katastasi = return_tk
                        elif (diabasmeni_leksi == '__name__'):
                                twrini_katastasi = name_tk
                        elif (diabasmeni_leksi == '__main__'):
                                twrini_katastasi = main_tk

        #elegxos arithmou na einai entos diastimatos [-(2^32-1), 2^32-1]
        if (twrini_katastasi == arithmos_tk):
                if (diabasmeni_leksi.isdigit() >= pow(2,32)):
                    twrini_katastasi = sfalma_arithmos_ektos_oriwn

        #Elegxos sfalmatwn
        if(twrini_katastasi==sfalma_paranomo_sumbolo):
                print("Yparxei kapoio mi apodekto sumbolo")
        elif(twrini_katastasi==sfalma_gramma_meta_apo_psifio):
                print("Den mporei na uparxei gramma meta apo psifio")
        elif(twrini_katastasi==sfalma_arithmos_ektos_oriwn):
                print("O arithmos den anikei sto diastima [-(2^32-1),2^32-1]")
        elif(twrini_katastasi==sfalma_sxolia_meta_apo_telos_arxeiou):
                print("Teleiwse to arxeio alla den ekleisan ta sxolia pou eixan anoiksei")
        elif(twrini_katastasi==sfalma_megali_leksi):
                print("Mia leksi den mporei na exei panw apo 30 xaraktires")
        elif(twrini_katastasi==sfalma_dollario_mono_tou):
                print("Den mporei i leksi na einai ena dollario mono tou")
        elif(twrini_katastasi==sfalma_slash_mono_tou):
                print("Den mporei i leksi einai ena '/' mono tou")
        elif(twrini_katastasi==sfalma_aristero_aggkistro_mono_tou):
                print("Den mporei i leksi einai ena { mono tou")
        elif(twrini_katastasi==sfalma_deksi_agkistro_mono_tou):
                print("Den mporei i leksi einai ena } mono tou")
        elif(twrini_katastasi==sfalma_leksi_ksekina_me_katw_paula):
                print("Den mporei i leksi de ginetai na ksekina me _")
        elif(twrini_katastasi==sfalma_diaisi_moni_tis):
                print("Den mporei i leksi einai ena # mono tou")
        elif(twrini_katastasi==sfalma_thaumastiko_mono_tou):
                print("Den mporei na uparxei ! mono tou")

        apotelesma_lektikou.append(twrini_katastasi)
        apotelesma_lektikou.append(diabasmeni_leksi)
        apotelesma_lektikou.append(grammicounter)
        grammi=grammicounter

        return apotelesma_lektikou


# ENDIAMESOS KWDIKAS

global listaTetradwn         #Lista olwn twn tetradwn tou endiamesou kwdika
listaTetradwn = []
listaTetradwnTeliki = []
arithmos_tetradas = 1                #Arithmos tetradas

def nextQuad():
        global arithmos_tetradas
        
        return arithmos_tetradas

def genQuad(operator, operand1, operand2, operand3):
        global arithmos_tetradas
        global listaTetradwn
        global listaTetradwnTeliki
        string = nextQuad()
        arithmos_tetradas +=1   
        orismata = [string, operator, operand1, operand2, operand3]
        list = []
        for i in orismata:
                list.append(i)
        listaTetradwn.append(list)       
        listaTetradwnTeliki.append(list)
        return list

ArithmosProswrinisMetablitis = 0
def newTemp():
        global ArithmosProswrinisMetablitis
        string1 = '%'
        string2 = str(ArithmosProswrinisMetablitis)
        list = [string1]
        list += string2
        tempVariable=""
        for element in list:
                tempVariable += element
        ArithmosProswrinisMetablitis +=1
        
        entity = Entity()
        entity.type = 'ProswriniMetabliti'
        entity.name = tempVariable
        entity.tempVar.offset = compute_offset()
        new_entity(entity)

        
        return tempVariable
def emptyList():
        listaDeiktwn = []       
        
        return listaDeiktwn
def makeList(label):
        lista = [label]
        
        return lista
def merge(list1, list2):
        list=[]
        list += list1 + list2

        return list
def backPatch(list, label):
        global listaTetradwn
        for i in range(len(list)):
                for j in range(len(listaTetradwn)):
                        if(list[i]==listaTetradwn[j][0] and listaTetradwn[j][4]=='_'):
                                listaTetradwn[j][4] = label
                                break;  
        return

# PINAKA SYMBOLWN

global listofScopes
listofScopes = [] 
class Argument():
        def __init__(self):
                self.name = ''      
                self.type = 'Int'      
class Entity():
        def __init__(self):
                self.name = ''               
                self.type = ''                                                #  'Metabliti' or 'Ypoprogramma' or 'Parametros' or 'ProswriniMetabliti'
                self.variable = self.Variable()
                self.upoprogramma = self.Ypoprogramma()
                self.parameter = self.Parameter()
                self.tempVar = self.TempVar()
                
        class Variable: 
                def __init__(self):
                        self.type = 'Int'    
                        self.offset = 0     
        class Ypoprogramma: 
                def __init__(self):
                        self.type = 'Function'                     
                        self.startQuad = 0      
                        self.framelength = 0                
                        self.argumentList = []  
                        self.nestingLevel = 0                
                        
        class Parameter: 
                def __init__(self):
                        self.mode = 'CV'     
                        self.offset = 0                        
        class TempVar: 
                def __init__(self):
                        self.type = 'Int'  
                        self.offset = 0                 
class Scope():
        def __init__(self):
                self.name = ''                  
                self.entityList = []            
                self.nestingLevel = 0            

def new_argument(object): 
        global listofScopes
        global korufaioScope
        global megethos 
        megethos = len(listofScopes)
        korufaioScope = listofScopes[megethos-1]
        korufaioScope.entityList[-1].upoprogramma.argumentList.append(object) 
        
def new_entity(object):  
        global listofScopes
        global korufaioScope
        global megethos 
        megethos = len(listofScopes)
        korufaioScope = listofScopes[megethos-1]

        korufaioScope.entityList.append(object)  

korufaioScope = None    

def new_scope(name): 
        global listofScopes
        global korufaioScope
        epomenoScope = Scope()   
        epomenoScope.name = name
        listofScopes.append(epomenoScope)
        if(korufaioScope == None): 
                epomenoScope.nestingLevel = 0
        else:
                epomenoScope.nestingLevel = korufaioScope.nestingLevel + 1
        korufaioScope = listofScopes[len(listofScopes)-1]

def delete_scope(): 
        global listofScopes
        global megethos
        global korufaioScope
        megethos = len(listofScopes)
        freeScope = korufaioScope
        korufaioScope = listofScopes[megethos-2] 
        i = len(listofScopes[megethos-1].entityList)
        while i < 0 :
                korufaioScope.entityList.pop(i-1)
                i = i -1
        listofScopes.pop(megethos-1)
        del freeScope

def compute_offset():
        global korufaioScope
        global megethos
        counter = 0
        megethos = len(listofScopes)
        korufaioScope = listofScopes[megethos-1]
        if(korufaioScope.entityList is not []):
                for entity in korufaioScope.entityList :
                        if(entity.type == 'Metabliti' or entity.type == 'ProswriniMetabliti' or entity.type=='Parametros'):  
                                counter += 1
        offset =(4 *counter )+ 12
        return offset

def compute_framelength():
        global korufaioScope
        global megethos
        megethos = len(listofScopes)
        listofScopes[megethos-2].entityList[-1].upoprogramma.framelength = compute_offset()


def compute_startQuad():
        global korufaioScope
        global megethos
        megethos = len(listofScopes)
        listofScopes[megethos-2].entityList[-1].upoprogramma.startQuad = nextQuad()


def add_parameters():  
        global korufaioScope
        global listofScopes
        global megethos

        megethos = len(listofScopes)

        for argument in listofScopes[megethos-2].entityList[-1].upoprogramma.argumentList: 
                entity = Entity() 
                entity.name = argument.name
                entity.type = 'Parametros'
                entity.parameter.mode = 'CV'
                entity.parameter.offset = compute_offset()
                new_entity(entity)

        
def searchScope(name):
        global listofScopes
        global korufaioScope
        global megethos
        megethos = len(listofScopes)
        counter2 = 0
        while (counter2 < len(listofScopes)):
                scope = listofScopes[megethos-1]
                megethos = megethos -1
                for entity in scope.entityList:
                        if(entity.name == name):
                                return (scope,entity)
                counter2 += 1
        print("Den uparxei ston pinaka sumbolwn zeugari epipedou kai eggrafis me onoma eggrafis " + str(name))
        exit()

# TELIKOS KWDIKAS

ascFile = open('ascFile.s', 'w')
ascFile.write('      \n\n\n')



def gnlvcode(name):
        global korufaioScope
        global ascFile
        global megethos
        megethos = len(listofScopes)
        korufaioScope = listofScopes[megethos-1]
        ascFile.write('lw t0,-4(sp)\n')
        (scope1,entity1) = searchScope (name)
        counter = korufaioScope.nestingLevel - scope1.nestingLevel -1 
        for i in range(0,counter):
                ascFile.write('lw t0,-4(t0)\n')
        if (entity1.type == 'Metabliti'):
                apostasi = entity1.variable.offset
        elif ( entity1.type == 'Parametros' ):
                apostasi = entity1.parameter.offset
        ascFile.write('addi t0,t0,-%d\n' %(apostasi))

def loadvr(v,r):
        global korufaioScope
        global ascFile
        global megethos 
        global grammi_endiamesou
        megethos = len(listofScopes)
        korufaioScope = listofScopes[megethos-1]

        if v.isdigit() :
                ascFile.write('li t%d,%s\n' %(r,v))
        else:
                (scope1, entity1) = searchScope (v)
                if(scope1.nestingLevel == 0 and entity1.type == 'Metabliti'):
                        ascFile.write('lw t%d, -%d(gp)\n' %(r,entity1.variable,offset))
                elif(scope1.nestingLevel == 0 and entity1.type == 'ProswriniMetabliti'):
                        ascFile.write('lw t%d, -%d(gp)\n' %(r,entity1.tempVar.offset))
                elif(scope1.nestingLevel == korufaioScope.nestingLevel):
                        if entity1.type == 'Metabliti':
                                ascFile.write('lw t%d, -%d(sp)\n' %(r,entity1.variable.offset))
                        elif entity1.type == 'ProswriniMetabliti' :
                                ascFile.write('lw t%d, -%d(sp)\n' %(r,entity1.tempVar.offset))
                        elif entity1.type == 'Parametros' :
                                ascFile.write('lw t%d, -%d(sp)\n' %(r,entity1.parameter.offset))
                elif scope1.nestingLevel < korufaioScope.nestingLevel :
                        if entity1.type == 'Metabliti':
                                gnlvcode(v)
                                ascFile.write('lw t%d, (t0)\n' %(r))
                        elif entity1.type == 'Parametros' and entity1.parameter.mode == 'CV':
                                gnlvcode(v)
                                ascFile.write('lw t%d, (t0)\n' %(r))

def storerv(r,v):
        global korufaioScope
        global ascFile
        global megethos
        megethos = len(listofScopes)
        korufaioScope = listofScopes[megethos-1]

        (scope1,entity1) = searchScope(v)

        if scope1.nestingLevel == 0 and entity1.type == 'Metabliti':
                ascFile.write('sw t%d, -%d(gp)\n' %(r,entity1.variable.offset))
        elif scope1.nestingLevel == 0 and entity1.type == 'ProswriniMetabliti':
                ascFile.write('sw t%d, -%d(gp)' %(r,entity1.tempVar.offset))
        elif scope1.nestingLevel == korufaioScope.nestingLevel :
                if entity1.type == 'Metabliti' :
                        ascFile.write('sw t%d, -%d(sp)\n' %(r,entity1.variable.offset))
                elif entity1.type == 'ProswriniMetabliti' :
                        ascFile.write('sw t%d, -%d(sp)\n' %(r,entity1.tempVar.offset))
                elif entity1.type == 'Parametros' and entity1.parameter.mode == 'CV':
                        ascFile.write('sw t%d, -%d(sp)\n' %(r,entity1.parameter.offset))
        elif scope1.nestingLevel < korufaioScope.nestingLevel :
                if entity1.type == 'Metabliti' :
                        gnlvcode(v)
                        ascFile.write('sw t%d, (t0)\n' %(r))
                elif entity1.type == 'Parametros' and entity1.parameter.mode == 'CV' :
                        gnlvcode(v)
                        ascFile.write('sw t%d, (t0)\n' %(r))



grammi_endiamesou = -1
def telikos():
        global korufaioScope
        global listaTetradwn
        global ascFile
        global grammi_endiamesou

        for i in range(len(listaTetradwn)):
                ascFile.write('L' + str(listaTetradwn[i][0]) + ': \n')
                if(listaTetradwn[i][1] == 'jump'):
                        ascFile.write('j L'+str(listaTetradwn[i][4]) + '\n')
                elif(listaTetradwn[i][1] == '+' or listaTetradwn[i][1] == '-' or listaTetradwn[i][1] == '*' or listaTetradwn[i][1] == '//' ):
                        if(listaTetradwn[i][1] == '-'):
                                loadvr(listaTetradwn[i][2],1)
                                loadvr(listaTetradwn[i][3],2)
                                ascFile.write('sub,t1,t1,t2' + '\n')
                                storerv(1,listaTetradwn[i][4])
                        elif(listaTetradwn[i][1] == '+'):
                                loadvr(listaTetradwn[i][2],1)
                                loadvr(listaTetradwn[i][3],2)
                                ascFile.write('add,t1,t1,t2' + '\n')
                                storerv(1,listaTetradwn[i][4])
                        elif(listaTetradwn[i][1] == '//'):
                                loadvr(listaTetradwn[i][2],1)
                                loadvr(listaTetradwn[i][3],2)
                                ascFile.write('div,t1,t1,t2' + '\n')
                                storerv(1,listaTetradwn[i][4])
                        elif(listaTetradwn[i][1] == '*'):
                                loadvr(listaTetradwn[i][2],1)
                                loadvr(listaTetradwn[i][3],2)
                                ascFile.write('mul,t1,t1,t2' + '\n')
                                storerv(1,listaTetradwn[i][4])
                elif(listaTetradwn[i][1] == 'inp'):
                        ascFile.write('li a7,5' + '\n')
                        ascFile.write('ecall' + '\n')
                        storerv(1,listaTetradwn[i][2])
                elif(listaTetradwn[i][1] == 'out'):
                        loadvr(listaTetradwn[i][2],1)
                        ascFile.write('li a0,44' +'\n')
                        ascFile.write('li a7,1'+'\n')
                        ascFile.write('ecall'+'\n')
                elif(listaTetradwn[i][1] == '==' or listaTetradwn[i][1] == '!=' or listaTetradwn[i][1] == '<' or listaTetradwn[i][1] == '>' or listaTetradwn[i][1] == '<=' or listaTetradwn[i][1] == '>='):
                        if(listaTetradwn[i][1] == '=='):
                                loadvr(listaTetradwn[i][2],1)
                                loadvr(listaTetradwn[i][3],2)
                                ascFile.write('beq,t1,t2,L'+str(listaTetradwn[i][4])+'\n')
                        elif(listaTetradwn[i][1] == '!='):
                                loadvr(listaTetradwn[i][2],1)
                                loadvr(listaTetradwn[i][3],2)
                                ascFile.write('bne,t1,t2,L'+str(listaTetradwn[i][4])+'\n')
                        elif(listaTetradwn[i][1] == '<'):
                                loadvr(listaTetradwn[i][2],1)
                                loadvr(listaTetradwn[i][3],2)
                                ascFile.write('blt,t1,t2,L'+str(listaTetradwn[i][4])+'\n')
                        elif(listaTetradwn[i][1] == '>'):
                                loadvr(listaTetradwn[i][2],1)
                                loadvr(listaTetradwn[i][3],2)
                                ascFile.write('bgt,t1,t2,L'+str(listaTetradwn[i][4])+'\n')
                        elif(listaTetradwn[i][1] == '<='):
                                loadvr(listaTetradwn[i][2],1)
                                loadvr(listaTetradwn[i][3],2)
                                ascFile.write('ble,t1,t2,L'+str(listaTetradwn[i][4])+'\n')
                        elif(listaTetradwn[i][1] == '>='):
                                loadvr(listaTetradwn[i][2],1)
                                loadvr(listaTetradwn[i][3],2)
                                ascFile.write('bge,t1,t2,L'+str(listaTetradwn[i][4])+'\n')
                elif(listaTetradwn[i][1] == ':='):
                        loadvr(listaTetradwn[i][2],1)
                        storerv(1,listaTetradwn[i][4])
                elif(listaTetradwn[i][1] == 'retv'):
                        loadvr(listaTetradwn[i][2],1)
                        ascFile.write('lw t0,-8(sp)\n')
                        ascFile.write('sw t1,(t0)\n')
                        ascFile.write('lw ra,(sp)\n')
                        ascFile.write('jr ra\n')
                elif(listaTetradwn[i][1] == 'call'):
                        grammi_endiamesou = -1
                        (scope1,entity1) = searchScope (listaTetradwn[i][2])
                        if korufaioScope.nestingLevel == entity1.upoprogramma.nestingLevel:
                                ascFile.write('lw t0, -4(sp)\n')
                                ascFile.write('sw t0, -4(fp)\n')
                        elif korufaioScope.nestingLevel < entity1.upoprogramma.nestingLevel:
                                ascFile.write('sw sp, -4(fp)\n')

                        ascFile.write('addi sp, sp, %d \n' %(entity1.upoprogramma.framelength))
                        ascFile.write('jal L%d\n' %(entity1.upoprogramma.startQuad))
                        ascFile.write('addi sp,sp, -%d\n' %(entity1.upoprogramma.framelength))
                elif(listaTetradwn[i][1] == 'par'):
                        if grammi_endiamesou == -1:
                                metritis = i
                                onoma_sunartisis = ""
                                while metritis>=i:

                                        if (listaTetradwn[metritis][1] == 'call'):  
                                                onoma_sunartisis = str(listaTetradwn[metritis][2])  
                                                break 
                                        
                                        metritis += 1
                                (scope1,entity1) = searchScope (onoma_sunartisis)
                                ascFile.write('addi fp,sp,%d\n' %(entity1.upoprogramma.framelength))
                                grammi_endiamesou = 0
                        if(listaTetradwn[i][3] == 'CV'):
                                loadvr(listaTetradwn[i][2],0)
                                ascFile.write('sw t0, -%d(fp)\n' %(4*grammi_endiamesou + 12))
                                grammi_endiamesou += 1
                        elif (listaTetradwn[i][3] == 'RET'):
                                (scope1,entity1) = searchScope (listaTetradwn[i][2])
                                ascFile.write('addi t0,sp, -%d\n' %(entity1.tempVar.offset))
                                ascFile.write('sw t0, -8(fp)\n')
                elif(listaTetradwn[i][1] == 'begin_block'):
                        if korufaioScope.nestingLevel ==0 :
                                ascFile.seek(0, os.SEEK_SET)
                                ascFile.write('j L%d\n' %(listaTetradwn[i][0]))
                                ascFile.seek(0, os.SEEK_END)
                                ascFile.write('addi sp,sp,%d\n' %(compute_offset()))
                                ascFile.write('mv gp,sp\n')
                        else: 
                                ascFile.write('sw ra,(sp)\n')
                elif(listaTetradwn[i][1] == 'end_block' and korufaioScope.nestingLevel != 0):
                        ascFile.write('lw ra,(sp)\n')
                        ascFile.write('jr ra\n')
                elif(listaTetradwn[i][1] == 'halt'):
                        ascFile.write('li a0,0\n')
                        ascFile.write('li a7,93\n')
                        ascFile.write('ecall\n')
                        
        listaTetradwn = []







#Syntaktikos Analyths

def syntax_an():
        global grammi
        global apotelesmaLektikou
        apotelesmaLektikou= lex()
        grammi = apotelesmaLektikou[2]

        def startRule():

            scope = new_scope('main')
            def_main_part()
            call_main_part()

        def def_main_part():
            global apotelesmaLektikou
            
            def_main_function()
            while(apotelesmaLektikou[0] == def_tk):
                 def_main_function()

        def def_main_function():
                global grammi 
                global apotelesmaLektikou    
                if(apotelesmaLektikou[0] == def_tk):
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]        
                        if(apotelesmaLektikou[0] == leksi_tk):
                                name = apotelesmaLektikou[1]
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]
                                if(apotelesmaLektikou[0] == anoigma_parenthesis_tk):
                                        apotelesmaLektikou = lex()
                                        grammi = apotelesmaLektikou[2]
                                        if(apotelesmaLektikou[0] == kleisimo_parenthesis_tk):
                                                apotelesmaLektikou = lex()
                                                grammi = apotelesmaLektikou[2]
                                                if(apotelesmaLektikou[0] == anwkatw_teleia_tk):
                                                      apotelesmaLektikou = lex()
                                                      grammi = apotelesmaLektikou[2]
                                                      if(apotelesmaLektikou[0] == anoigma_block_tk):
                                                          apotelesmaLektikou = lex()
                                                          grammi = apotelesmaLektikou[2]

                                                          ent = Entity()
                                                          ent.type = 'Ypoprogramma'
                                                          ent.name = name
                                                          ent.upoprogramma.type = 'Function'
                                                          new_entity(ent)
                                                          new_scope(name)
                                                          declarations()
                                                          while(apotelesmaLektikou[0] == def_tk):
                                                              def_function()
                                                          genQuad('begin_block',name,'_','_')
                                                          compute_startQuad()

                                                          statements()   

                                                          compute_framelength()
                                                          genQuad('end_block',name,'_','_')   

                                                          pinakas_write()
                                                          #telikos() 
                                                          delete_scope()                                                 
                                                          if(apotelesmaLektikou[0] == kleisimo_block_tk):
                                                              apotelesmaLektikou = lex()
                                                              grammi = apotelesmaLektikou[2]
                                                          else:
                                                              print("Den kleinei to mplok me '#}'",grammi)
                                                              exit(-1)
                                                      else:
                                                           print("Den anoigei to block me '#{'",grammi)
                                                           exit(-1)
                                                else:
                                                      print("Den uparxei anwkate teleia ':' meta to kalesma mias main",grammi)
                                                      exit(-1)
                                        else:
                                                print("Den kleinei i parenthesi meta to kalesma mias main",grammi)
                                                exit(-1)
                                else:
                                        print("Den anoigei i parenthesi meta to kalesma mias main",grammi)
                                        exit(-1)
                        else:
                                print("Den yparxei onoma main",grammi)
                                exit(-1)
                else:
                         print("Den uparxei i leksi def stin arxi tou programmatos",grammi)
                         exit(-1)
        def def_function():
                global grammi 
                global apotelesmaLektikou      
                if(apotelesmaLektikou[0] == def_tk):
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                        if(apotelesmaLektikou[0] == leksi_tk):
                                name = apotelesmaLektikou[1]
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]
                                if(apotelesmaLektikou[0] == anoigma_parenthesis_tk):
                                        apotelesmaLektikou = lex()
                                        grammi = apotelesmaLektikou[2]

                                        ent = Entity()
                                        ent.type = 'Ypoprogramma'
                                        ent.name = name
                                        ent.upoprogramma.type = 'Function'
                                        new_entity(ent)
                                        id_list(0)
                                        if(apotelesmaLektikou[0] == kleisimo_parenthesis_tk):
                                                apotelesmaLektikou = lex()
                                                grammi = apotelesmaLektikou[2]
                                                if(apotelesmaLektikou[0] == anwkatw_teleia_tk):
                                                      apotelesmaLektikou = lex()
                                                      grammi = apotelesmaLektikou[2]
                                                      if(apotelesmaLektikou[0] == anoigma_block_tk):
                                                          apotelesmaLektikou = lex()
                                                          grammi = apotelesmaLektikou[2]

                                                          new_scope(name)
                                                          add_parameters()
                                                          declarations()
                                                          while(apotelesmaLektikou[0] == def_tk):
                                                              def_function()
                                                          genQuad('begin_block',name,'_','_')
                                                          compute_startQuad()
                                                          statements()
                                                          compute_framelength()
                                                          genQuad('end_block',name,'_','_')
                                                          pinakas_write()
                                                          #telikos()
                                                          delete_scope()
                                                          if(apotelesmaLektikou[0] == kleisimo_block_tk):
                                                              apotelesmaLektikou = lex()
                                                              grammi = apotelesmaLektikou[2]
                                                          else:
                                                              print("Den kleinei block me '#}' meta to kalesma mias function",grammi)
                                                              exit(-1)
                                                      else:
                                                           print("Den anoigei block me '#{' prin ta orismata mias function",grammi)
                                                           exit(-1)
                                                else:
                                                      print("Den uparxei anwkatw teleia meta to kalesma kapoias function",grammi)
                                                      exit(-1)
                                        else:
                                                print("Den kleinei h deksia parenthesi meta to kalesma kapoias function",grammi)
                                                exit(-1)
                                else:
                                        print("Den anoigei h aristeri parenthesi meta to kalesma kapoias function",grammi)
                                        exit(-1)
                        else:
                                print("Den yparxei onoma function",grammi)
                                exit(-1)
                else:
                         print("Den uparxei i leksi def stin arxi tou programmatos",grammi)
                         exit(-1)
        def declarations():
            global apotelesmaLektikou            
            while(apotelesmaLektikou[0] == declare_tk):
                 declaration_grammi()
        def declaration_grammi():
                global apotelesmaLektikou 
                if (apotelesmaLektikou[0] == declare_tk):
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                        id_list(1)
        def id_list(flag):
                global grammi 
                global apotelesmaLektikou
                if(apotelesmaLektikou[0] == leksi_tk):
                        name = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]

                        if(flag == 1):
                                ent = Entity()
                                ent.type = 'Metabliti'
                                ent.name = name
                                ent.variable.offset = compute_offset()
                                new_entity(ent)
                        else:
                                arg = Argument()
                                arg.name = name
                                arg.parMode = 'CV'
                                new_argument(arg)
                        while(apotelesmaLektikou[0] == koma_tk):
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]
                                if(apotelesmaLektikou[0] == leksi_tk):
                                        name = apotelesmaLektikou[1]
                                        apotelesmaLektikou = lex()
                                        grammi = apotelesmaLektikou[2]
                                        if(flag==1):
                                                ent = Entity()
                                                ent.type = 'Metabliti'
                                                ent.name = name
                                                ent.variable.offset = compute_offset()
                                                new_entity(ent)
                                        else:
                                                arg = Argument()
                                                arg.name = name
                                                arg.parMode = 'CV'
                                                new_argument(arg)
                                else:
                                        print("Den uparxei leksi meta apo komma", grammi)
                                        exit(-1)               
        def statement():
           global grammi 
           global apotelesmaLektikou
           if(apotelesmaLektikou[0]==leksi_tk or apotelesmaLektikou[0]==print_tk or apotelesmaLektikou[0]==return_tk):
                simple_statement()
           elif(apotelesmaLektikou[0]==if_tk or apotelesmaLektikou[0]==while_tk):
                structured_statement()
           else:
                print("Yparxei problima me ta orismata", grammi)
                exit(-1)
        def statements():
           global apotelesmaLektikou
           statement()
           while(apotelesmaLektikou[0]==leksi_tk or apotelesmaLektikou[0]==print_tk or apotelesmaLektikou[0]==return_tk or apotelesmaLektikou[0]==if_tk or apotelesmaLektikou[0]==while_tk):
                statement()
        def simple_statement():
           global apotelesmaLektikou
           if(apotelesmaLektikou[0]==leksi_tk):
                assignment_stat()
           elif(apotelesmaLektikou[0]==print_tk):
                print_stat()
           elif(apotelesmaLektikou[0]==return_tk):
                return_stat()
        def structured_statement():
           global apotelesmaLektikou
           if(apotelesmaLektikou[0]==if_tk):
                if_stat()
           elif(apotelesmaLektikou[0]==while_tk):
                while_stat()
        def assignment_stat():
                global apotelesmaLektikou
                global grammi
                if(apotelesmaLektikou[0] == leksi_tk):
                        leksh = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                        if(apotelesmaLektikou[0] == anathesi_tk):
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]
                                if(apotelesmaLektikou[0] == int_tk):
                                    apotelesmaLektikou = lex()
                                    grammi = apotelesmaLektikou[2]
                                    genQuad('inp', leksh, '_', '_')
                                    if(apotelesmaLektikou[0] == anoigma_parenthesis_tk):
                                        apotelesmaLektikou = lex()
                                        grammi = apotelesmaLektikou[2]
                                        if(apotelesmaLektikou[0] == input_tk):
                                            apotelesmaLektikou = lex()
                                            grammi = apotelesmaLektikou[2]
                                            if(apotelesmaLektikou[0] == anoigma_parenthesis_tk):
                                                 apotelesmaLektikou = lex()
                                                 grammi = apotelesmaLektikou[2]
                                                 if(apotelesmaLektikou[0] == kleisimo_parenthesis_tk):
                                                      apotelesmaLektikou = lex()
                                                      grammi = apotelesmaLektikou[2]
                                                      if(apotelesmaLektikou[0] == kleisimo_parenthesis_tk):
                                                          apotelesmaLektikou = lex()
                                                          grammi = apotelesmaLektikou[2]
                                                          if(apotelesmaLektikou[0] == erwtimatiko_tk):
                                                              apotelesmaLektikou = lex()
                                                              grammi = apotelesmaLektikou[2]
                                                          else:
                                                              print("Den uparxei erwtimatiko stin assignment_stat",grammi)
                                                              exit(-1)
                                                      else:
                                                           print("Den kleinei mia parenthesi stin assignment_stat",grammi)
                                                           exit(-1)
                                                 else:
                                                      print("Den kleinei mia parenthesi stin assignment_stat",grammi)
                                                      exit(-1)
                                            else:
                                                      print("Den anoigei mia parenthesi stin assignment_stat",grammi)
                                                      exit(-1)
                                        else:
                                                print("Den uparxei eisodos stin assignment_stat",grammi)
                                                exit(-1)
                                    else:
                                           print("Den anoigei mia parenthesi stin assignment_stat",grammi)
                                           exit(-1)
                                else:
                                    Eplace = expression()
                                    genQuad(':=', Eplace, '_', leksh)

                                    if(apotelesmaLektikou[0] == erwtimatiko_tk):
                                        apotelesmaLektikou = lex()
                                        grammi = apotelesmaLektikou[2]
                                    else:
                                        print("Den uparxei erwtimatiko sto kalesma stin assignment_stat",grammi)
                                        exit(-1)
                        else:
                                print("Den uparxei ison meta ti leksi", grammi)
                                exit(-1) 
                else:
                        print("Den uparxei leksi",grammi)
                        exit(-1)
        def print_stat():
                global apotelesmaLektikou
                global grammi
                if(apotelesmaLektikou[0] == print_tk):
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                        if(apotelesmaLektikou[0] == anoigma_parenthesis_tk):
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]

                                Eplace = expression()
                                genQuad('out', Eplace, '_', '_')

                                if(apotelesmaLektikou[0] == kleisimo_parenthesis_tk):
                                        apotelesmaLektikou = lex()
                                        grammi = apotelesmaLektikou[2]
                                        if(apotelesmaLektikou[0] == erwtimatiko_tk):
                                            apotelesmaLektikou = lex()
                                            grammi = apotelesmaLektikou[2]
                                        else:
                                            print("Den uparxei erwtimatiko sto kalesma tis print_stat",grammi)
                                            exit(-1)
                                else:
                                        print("Den kleinei i parenthesi tis print_stat",grammi)
                                        exit(-1)
                        else:
                                print("Den anoigei i parenthesi tis print_stat", grammi)
                                exit(-1)
                else:
                        print("Den uparxei print",grammi)
                        exit(-1)
        def return_stat():
                global apotelesmaLektikou
                global grammi
                if(apotelesmaLektikou[0] == return_tk):
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                        if(apotelesmaLektikou[0] == anoigma_parenthesis_tk):
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]

                                Eplace = expression()
                                genQuad('retv', Eplace, '_', '_')

                                if(apotelesmaLektikou[0] == kleisimo_parenthesis_tk):
                                        apotelesmaLektikou = lex()
                                        grammi = apotelesmaLektikou[2]
                                        if(apotelesmaLektikou[0] == erwtimatiko_tk):
                                            apotelesmaLektikou = lex()
                                            grammi = apotelesmaLektikou[2]
                                        else:
                                            print("Den uparxei erwtimatiko stin return_stat",grammi)
                                            exit(-1)
                                else:
                                        print("Den kleinei i parenthesi stin return_stat",grammi)
                                        exit(-1)
                        else:
                                print("Den anoigei i parenthesi stin return_stat", grammi)
                                exit(-1)
                else:
                        print("Den uparxei return",grammi)
                        exit(-1)
        def if_stat():
                global apotelesmaLektikou
                global grammi
                if(apotelesmaLektikou[0] == if_tk):
                        apotelesmaLektikou= lex()
                        grammi = apotelesmaLektikou[2]
                        if(apotelesmaLektikou[0] == anoigma_parenthesis_tk):
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]
                                B = condition()
                                backPatch(B[0], nextQuad())
                                if(apotelesmaLektikou[0]== kleisimo_parenthesis_tk):
                                        apotelesmaLektikou = lex()
                                        grammi = apotelesmaLektikou[2]
                                        if(apotelesmaLektikou[0] == anwkatw_teleia_tk):
                                             apotelesmaLektikou = lex()
                                             grammi = apotelesmaLektikou[2]
                                             if(apotelesmaLektikou[0] == anoigma_block_tk):
                                                    apotelesmaLektikou = lex()
                                                    grammi = apotelesmaLektikou[2]
                                                    statements()
                                                    ifList = makeList(nextQuad())
                                                    genQuad('jump', '_', '_', '_')
                                                    backPatch(B[1], nextQuad())
                                                    if(apotelesmaLektikou[0] == kleisimo_block_tk):
                                                        apotelesmaLektikou = lex()
                                                        grammi = apotelesmaLektikou[2]
                                                    else:
                                                        print("Den kleinei to block me '#}' meta apo kapoia if",grammi)
                                                        exit(-1)
                                             else:
                                                    statement()
                                                    ifList = makeList(nextQuad())
                                                    genQuad('jump', '_', '_', '_')
                                                    backPatch(B[1], nextQuad())
                                             if(apotelesmaLektikou[0] == else_tk):
                                                apotelesmaLektikou = lex()
                                                grammi = apotelesmaLektikou[2]
                                                if(apotelesmaLektikou[0] == anwkatw_teleia_tk):
                                                    apotelesmaLektikou = lex()
                                                    grammi = apotelesmaLektikou[2]
                                                    if(apotelesmaLektikou[0] == anoigma_block_tk):
                                                          apotelesmaLektikou = lex()
                                                          grammi = apotelesmaLektikou[2]
                                                          statements()
                                                          backPatch(ifList, nextQuad())
                                                          if(apotelesmaLektikou[0] == kleisimo_block_tk):
                                                              apotelesmaLektikou = lex()
                                                              grammi = apotelesmaLektikou[2]
                                                          else:
                                                              print("Den kleinei kapoio block me '#}' meta apo kapoia if",grammi)
                                                              exit(-1)
                                                    else:
                                                          statement()
                                                          backPatch(ifList, nextQuad())
                                                else:
                                                    print("Den uparxei anwkatw teleia meta to else",grammi)
                                                    exit(-1)
                                        else:
                                              print("Den uparxei anwkatw teleia meta tis sunthikes tou if",grammi)
                                              exit(-1)
                                else:
                                        print("Den kleinei i parenthesi meta tis sunthikes tou if", grammi)
                                        exit(-1)
                        else:
                                print("Den anoigei parenthesi prin tis sunthikes tou if", grammi)
                                exit(-1)
                else:
                        print("Den uparxei if",grammi)
                        exit(-1)
        def while_stat():
                global apotelesmaLektikou
                global grammi
                if(apotelesmaLektikou[0] == while_tk):
                        apotelesmaLektikou= lex()
                        grammi = apotelesmaLektikou[2]
                        if(apotelesmaLektikou[0] == anoigma_parenthesis_tk):
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]
                                Bquad=nextQuad()
                                B = condition()
                                backPatch(B[0], nextQuad())
                                if(apotelesmaLektikou[0]== kleisimo_parenthesis_tk):
                                        apotelesmaLektikou = lex()
                                        grammi = apotelesmaLektikou[2]
                                        if(apotelesmaLektikou[0] == anwkatw_teleia_tk):
                                             apotelesmaLektikou = lex()
                                             grammi = apotelesmaLektikou[2]
                                             if(apotelesmaLektikou[0] == anoigma_block_tk):
                                                    apotelesmaLektikou = lex()
                                                    grammi = apotelesmaLektikou[2]
                                                    statements()
                                                    genQuad('jump', '_', '_', Bquad)
                                                    backPatch(B[1], nextQuad())
                                                    if(apotelesmaLektikou[0] == kleisimo_block_tk):
                                                        apotelesmaLektikou = lex()
                                                        grammi = apotelesmaLektikou[2]
                                                    else:
                                                        print("Den kleinei block me '#}' meta to kalesma kapoias while",grammi)
                                                        exit(-1)
                                             else:
                                                    statement()
                                                    genQuad('jump', '_', '_', Bquad)
                                                    backPatch(B[1], nextQuad())
                                        else:
                                              print("Den uparxei anwkatw teleia tis sunthikes tou while",grammi)
                                              exit(-1)
                                else:
                                        print("Den kleinei i parenthesi meta tis sunthikes tou while", grammi)
                                        exit(-1)
                        else:
                                print("Den anoigei parenthesi prin ta orismata tou while", grammi)
                                exit(-1)
                else:
                        print("Den uparxei",grammi)
                        exit(-1)
        def expression():
                global apotelesmaLektikou
                global grammi
                optional_sign()
                T1place = term()
                while(apotelesmaLektikou[0]==prosthesi_tk or apotelesmaLektikou[0]==afairesi_tk):
                        telesitsProsthesis = ADD_OP()
                        T2place = term()

                        w = newTemp()
                        genQuad(telesitsProsthesis, T1place, T2place, w)
                        T1place = w
                Eplace = T1place
                return Eplace


        def term():
                global apotelesmaLektikou
                global grammi

                F1place = factor()
                while(apotelesmaLektikou[0]==pollaplasiasmos_tk or apotelesmaLektikou[0]==diairesi_tk):
                        PollaplasiasmosHDiairesi = MUL_OP()
                        F2place = factor()

                        w = newTemp()
                        genQuad(PollaplasiasmosHDiairesi, F1place, F2place, w)
                        F1place = w

                Tplace = F1place
                return Tplace
        def factor():
                global apotelesmaLektikou
                global grammi
                if(apotelesmaLektikou[0]==arithmos_tk):
                        number = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                elif(apotelesmaLektikou[0]==anoigma_parenthesis_tk):
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]

                        Eplace = expression()
                        number = Eplace

                        if(apotelesmaLektikou[0]==kleisimo_parenthesis_tk):
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]
                        else:
                                print("Den uparxei deksia parenthesi ')' meta to kalesma tis FACTOR ",grammi)
                                exit(-1)
                elif(apotelesmaLektikou[0]==leksi_tk):
                        numberProswrino = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                        number = idtail(numberProswrino)
                else:
                        print("Den uparxei constant i expression i variable stin FACTOR",grammi)
                        exit(-1)
                return number
        def idtail(name):
                global apotelesmaLektikou
                global grammi
                if(apotelesmaLektikou[0] == anoigma_parenthesis_tk ):
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                        actual_par_list()
                        w=newTemp()
                        genQuad('par', w, 'RET', '_')
                        genQuad('call', name, '_', '_')
                        if(apotelesmaLektikou[0]==kleisimo_parenthesis_tk):
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]
                                return w
                        else:
                                print("Den kleinei i parenthesi stin idtail",grammi)
                                exit(-1)
                else:
                        return name
        def actual_par_list():
                global apotelesmaLektikou
                global grammi 
                if (apotelesmaLektikou[0]==arithmos_tk or apotelesmaLektikou[0]==anoigma_parenthesis_tk or apotelesmaLektikou[0]==leksi_tk):
                    parametros = expression()
                    genQuad('par', parametros, 'CV', '_')
                    while(apotelesmaLektikou[0] == koma_tk):
                        apotelesmaLektikou  = lex()
                        grammi = apotelesmaLektikou[2]
                        parametros = expression()
                        genQuad('par', parametros, 'CV', '_')
        def optional_sign():
                global apotelesmaLektikou
                global grammi
                if(apotelesmaLektikou[0] == prosthesi_tk or apotelesmaLektikou[0] == afairesi_tk):
                        ADD_OP()
        def ADD_OP():
                global apotelesmaLektikou 
                global grammi
                if(apotelesmaLektikou[0]==prosthesi_tk):
                        telestis = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                elif(apotelesmaLektikou[0]==afairesi_tk):
                        telestis = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                return telestis
        def MUL_OP():
                global apotelesmaLektikou 
                global grammi
                if (apotelesmaLektikou[0] == pollaplasiasmos_tk):
                        telestisPollaplasiasmou = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                elif (apotelesmaLektikou[0] == diairesi_tk):
                        telestisPollaplasiasmou = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                return telestisPollaplasiasmou
        def condition():
                global apotelesmaLektikou
                global grammi
                Btrue = []
                Bfalse = []

                B1 = bool_term()

                Btrue = B1[0]
                Bfalse = B1[1]
                while(apotelesmaLektikou[0]==or_tk):
                        apotelesmaLektikou=lex()
                        grammi = apotelesmaLektikou[2]
                        backPatch(Bfalse, nextQuad())
                        
                        B2 = bool_term()

                        Btrue = merge(Btrue, B2[0])
                        Bfalse = BT2[1]
                return Btrue, Bfalse
        def bool_term():
                global apotelesmaLektikou
                global grammi
                Btrue = []
                Bfalse = []

                B1 = bool_factor()

                Btrue = B1[0]
                Bfalse = B1[1]
                while(apotelesmaLektikou[0]==and_tk):
                        apotelesmaLektikou=lex()
                        grammi = apotelesmaLektikou[2]
                        backPatch(Btrue, nextQuad())
                        
                        B2 = bool_factor()

                        Bfalse = merge(Bfalse, BF[1])
                        Btrue = B2[0]
                return Btrue, Bfalse
        def bool_factor():
                global apotelesmaLektikou
                global grammi
                Btrue = []
                Bfalse = []
                if(apotelesmaLektikou[0]==not_tk):
                        apotelesmaLektikou=lex()
                        grammi = apotelesmaLektikou[2]
                        if(apotelesmaLektikou[0]==anoigma_agkilis_tk):
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]
                                C = condition()
                                if(apotelesmaLektikou[0]==kleisimo_agkilis_tk):
                                        apotelesmaLektikou = lex()
                                        grammi = apotelesmaLektikou[2]
                                        BFtrue = C[1]
                                        BFfalse = C[0]
                                else:
                                        print("Den kleinei i agkuli meta tin sunthiki stin BOOLFACTOR ",grammi)
                                        exit(-1)
                        else:
                                print("Den anoigei i agkuli meta to not stin BOOLFACTOR", grammi)
                                exit(-1)
                elif(apotelesmaLektikou[0]==anoigma_agkilis_tk):
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                        C = condition()
                        if(apotelesmaLektikou[0]==kleisimo_agkilis_tk):
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]
                                Btrue = C[0]
                                Bfalse = C[1]
                        else:
                                print("Den kleinei i agkuli meta tin sunthiki stin BOOLFACTOR", grammi)
                                exit(-1)
                else:
                        Eplace1 = expression()
                        
                        telestisSugkrisis = REL_OP()
                        
                        Eplace2 = expression()
                        
                        Btrue=makeList(nextQuad())
                        genQuad(telestisSugkrisis, Eplace1, Eplace2, '_')
                        Bfalse=makeList(nextQuad())
                        genQuad('jump', '_', '_', '_')
                return Btrue, Bfalse
        def REL_OP():
                global apotelesmaLektikou 
                global grammi
                if(apotelesmaLektikou[0]==ison_tk):
                        telestisSugkrisis = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                elif(apotelesmaLektikou[0]==mikrotero_tk):
                        telestisSugkrisis = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                elif(apotelesmaLektikou[0]==mikrotero_i_iso_tk):
                        telestisSugkrisis = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                elif(apotelesmaLektikou[0]==diaforo_tk):
                        telestisSugkrisis = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                elif(apotelesmaLektikou[0]== megalutero_tk):
                        telestisSugkrisis = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                elif(apotelesmaLektikou[0]==megalutero_i_iso_tk):
                        telestisSugkrisis = apotelesmaLektikou[1]
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                else:
                        print("Den uparxei kapoio apo ta sumbola =,<,<=,!=,>=,>",grammi)
                        exit(-1)
                return telestisSugkrisis
        def call_main_part():
                global apotelesmaLektikou 
                global grammi
                if(apotelesmaLektikou[0] == if_tk):
                        apotelesmaLektikou = lex()
                        grammi = apotelesmaLektikou[2]
                        if(apotelesmaLektikou[0] == name_tk):
                                apotelesmaLektikou = lex()
                                grammi = apotelesmaLektikou[2]
                                if(apotelesmaLektikou[0] == ison_tk):
                                        apotelesmaLektikou = lex()
                                        grammi = apotelesmaLektikou[2]
                                        if(apotelesmaLektikou[0] == eisagwgika_tk):
                                                apotelesmaLektikou = lex()
                                                grammi = apotelesmaLektikou[2]
                                                if(apotelesmaLektikou[0] == main_tk):
                                                    apotelesmaLektikou = lex()
                                                    grammi = apotelesmaLektikou[2]
                                                    if(apotelesmaLektikou[0] == eisagwgika_tk):
                                                            apotelesmaLektikou = lex()
                                                            grammi = apotelesmaLektikou[2]
                                                            if(apotelesmaLektikou[0] == anwkatw_teleia_tk):
                                                                apotelesmaLektikou = lex()
                                                                grammi = apotelesmaLektikou[2]
                                                                genQuad('begin_block','main','_','_')
                                                                main_function_call()
                                                                while(apotelesmaLektikou[0] == leksi_tk):
                                                                     main_function_call()
                                                                genQuad('halt','_','_','_')
                                                                genQuad('end_block','main','_','_')

                                                                pinakas_write()
                                                                #telikos()
                                                                delete_scope()
                                                            else:
                                                                print("Den uparxei anwkatw teleia stin call_main_part",grammi)
                                                                exit(-1)
                                                    else:
                                                        print("Den uparxoun eisagwgika_tk stin call_main_part",grammi)
                                                        exit(-1)
                                                else:
                                                   print("Den uparxei main stin call_main_part",grammi)
                                                   exit(-1)
                                        else:
                                            print("Den uparxoun eisagwgika stin call_main_part",grammi)
                                            exit(-1)
                                else:
                                        print("Den uparxei == stin call_main_part",grammi)
                                        exit(-1)
                        else:
                                print("Den uparxei __name__ stin call_main_part",grammi)
                                exit(-1)
                else:
                         print("Den uparxei i leksi if stin call_main_part",grammi)
                         exit(-1)
        def main_function_call():
                global grammi 
                global apotelesmaLektikou
                if(apotelesmaLektikou[0] == leksi_tk):
                    genQuad('call', apotelesmaLektikou[1], '_', '_')
                    apotelesmaLektikou = lex()
                    grammi = apotelesmaLektikou[2]
                    if(apotelesmaLektikou[0] == anoigma_parenthesis_tk):
                          apotelesmaLektikou = lex()
                          grammi = apotelesmaLektikou[2]
                          if(apotelesmaLektikou[0] == kleisimo_parenthesis_tk):
                                    apotelesmaLektikou = lex()
                                    grammi = apotelesmaLektikou[2]    
                                    if(apotelesmaLektikou[0] == erwtimatiko_tk):
                                          apotelesmaLektikou = lex()
                                          grammi = apotelesmaLektikou[2]
                                    else:
                                          print("Den uparxei erwtimatiko stin main_function_call",grammi)
                                          exit(-1)
                          else:
                               print("Den kleinei i parenthesi stin main_function_call",grammi)
                               exit(-1)
                    else:
                          print("Den anoigei i parenthesi stin main_function_call",grammi)
                          exit(-1)
                else:
                         print("Den uparxei i leksi stin main_function_call",grammi)
                         exit(-1)
        startRule()


def pinakas_write():
        global listofScopes
        global megethos
        global korufaioScope
        megethos = len(listofScopes)
        counter1 =0
        while(counter1 < len(listofScopes)):
                scope = listofScopes[megethos-1]
                megethos = megethos - 1
                intF1.write("Epipedo: " +" \n" + "\t"+"onoma:"+ str(scope.name)+" bathos foliasmatos:"+str(scope.nestingLevel) + "\n")
                intF1.write("\t\tEggrafes:" + "\n")
                for entity in scope.entityList:
                        if(entity.type == 'Metabliti'):
                                intF1.write("\t\tEggrafi: " + " onoma:"+ str(entity.name)+"\t tupos:"+str(entity.type)+"\t tupos metablitis:"+str(entity.variable.type)+"\t apostasi:"+str(entity.variable.offset) + "\n")
                        elif(entity.type == 'ProswriniMetabliti'):
                                intF1.write("\t\tEggrafi: "+" onoma:"+str(entity.name)+"\t tupos:"+str(entity.type)+"\t tupos proswrinis metablitis:"+str(entity.tempVar.type)+"\t apostasi:"+str(entity.tempVar.offset)+ "\n")
                        elif(entity.type == 'Ypoprogramma'):
                                        intF1.write("\tEggrafi: "+" onoma:"+str(entity.name)+"\t tupos:"+str(entity.type)+"\t tupos sunartisis:"+str(entity.upoprogramma.type)+"\t prwti tetrada:"+str(entity.upoprogramma.startQuad)+ "\t mikos eggrafimatos:"+ str(entity.upoprogramma.framelength)+ "\n")
                                        intF1.write("\t\tOrismata:" + "\n")
                                        for arguments in entity.upoprogramma.argumentList:
                                                intF1.write("\t\tOrisma: "+" onoma:"+str(arguments.name)+"\t tupos parametrou:"+str(arguments.type)+"\t tropos persmatos:"+str(arguments.parMode) + "\n")
                        elif(entity.type == 'Parametros'):
                                intF1.write("\t\tEggrafi: "+" onoma:"+entity.name+"\t tupos:"+entity.type+"\t tropos perasmatos:"+entity.parameter.mode+"\t apostasi:"+str(entity.parameter.offset)+ "\n")
                counter1 +=1
intF1 = open('test.symb', 'w')

syntax_an()

def endiamesos_write(intF):
        counter = 0
        while counter < len(listaTetradwnTeliki):
                quad = listaTetradwnTeliki[counter]
                intF.write(str(quad[0]) + ":  " + quad[1] + "  " + str(quad[2]) + "  " + str(quad[3]) + "  " + str(quad[4]) + "\n" )
                counter += 1
intFile = open('test.int', 'w')
endiamesos_write(intFile)
intFile.close()


intF1.close()
ascFile.close()
print("OK")


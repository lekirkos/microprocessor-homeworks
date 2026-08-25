from numpy import random
import matplotlib.pyplot as plt
class Element:
	ElementType= ''
	Input= []
	Output=''
def testbench(inputs):
    lines = []
    list_ = open("test1.txt").readlines()
    start = open("test1.txt").read().split()
    esize=(len(list_))
    elemlist=[]
    temp=[]
    s=[]
    topinputs=[]
    listl_=[]
    ElementsTableSorted=[]
    L = 2
    SA = 0
    ElementTypes = ['NOT', 'AND', 'OR', 'XOR', 'NAND', 'NOR', 'XNOR']
    esw = 0
    SignalsTable = inputs.copy()
    if(start[0]=='top_inputs'):
        topinputs=list_[0].split()
        del topinputs[0]
        del list_[0]
        esize=(len(list_))
    for i in range(esize):
        temp = list_[i].split()
        extrainput=len(temp)-3
        elemlist.append(Element())
        elemlist[i].ElementType=temp[0]
        if(temp[1] in s):
            elemlist[i].Output=s.index(temp[1])
        else:
            s.append(temp[1])
            elemlist[i].Output=s.index(temp[1])
        if(temp[2] in s):
            elemlist[i].Input=[s.index(temp[2])]
        else:
            s.append(temp[2])
            if (start[0] != 'top_inputs'):
                topinputs.append(temp[2])
            elemlist[i].Input=[s.index(temp[2])]
        j = 0
        d = 3
        if(j<extrainput):
            if(temp[d] in s):
                elemlist[i].Input.append(s.index(temp[d]))
            else:
                if (start[0] != 'top_inputs'):
                    topinputs.append(temp[d])
                s.append(temp[d])
                elemlist[i].Input.append(s.index(temp[d]))
            j+=1
            d+=1
    for i in range(0,len(topinputs)):
            tempn = s.index(topinputs[i])
            for j in range(esize):
                if (tempn in elemlist[j].Input and ElementsTableSorted.count(elemlist[j])==0):
                    ElementsTableSorted.append(elemlist[j])
    for i in range(0,esize):
            for j in range(0,len(ElementsTableSorted)):
                if (ElementsTableSorted[j].Output in elemlist[i].Input and ElementsTableSorted.count(elemlist[i])==0):
                    ElementsTableSorted.append(elemlist[i])
    for i in range(len(s)):
        SignalsTable.append(0)
    for i in range(len(ElementsTableSorted)):
        SA = process(ElementsTableSorted[i],SignalsTable,SA)
    Ot=[]
    for i in range(len(inputs),len(SignalsTable)):
        Ot.append(SignalsTable[i])
    return Ot
def spAND(inputs):
    si = 1
    for i in range(len(inputs)):
        si *= inputs[i]
    esw = 2*si*(1-si)
    #print('AND Gate esw:',esw)
    return si
def spOR(inputs):
    s = 1-inputs[0]
    for i in range(1,len(inputs)):
        temp = 1-inputs[i]
        s *= temp
    s=1-s
    esw = 2*s*(1-s)
    #print('OR Gate esw:', esw)
    return s
def spNAND(inputs):
    s = inputs[0]
    for i in range(1,len(inputs)):
        s *= inputs[i]
    s = 1-s
    esw = 2 * s * (1 - s)
    #print('NAND Gate esw:', esw)
    return s
def spNOR(inputs):
    s = 1-inputs[0]
    for i in range(1,len(inputs)):
        temp = 1-inputs[i]
        s *=temp
    esw = 2 * s * (1 - s)
    #print('NOR Gate esw:', esw)
    return s
def spNOT(inputs):
    s= 1-inputs
    esw = 2 * s * (1 - s)
    #print('NOT Gate esw:', esw)
    return s
def spXOR(inputs):
    s = inputs[0]
    for i in range(1, len(inputs)):
        s = s + inputs[i] - 2 * s * inputs[i]
    esw = 2 * s * (1 - s)
    #print('XOR Gate esw:', esw)
    return s
def spXNOR(inputs):
    s = inputs[0]
    for i in range(1, len(inputs)):
        s = s + inputs[i] - 2 * s * inputs[i]
    s= 1-s
    esw = 2 * s * (1 - s)
    #print('XNOR Gate esw:', esw)
    return s
def process(Element,SignalsTable,SA):
    ELinputs=[]
    esw = 0
    for i in range(len(Element.Input)):
        ELinputs.append(SignalsTable[Element.Input[i]])
    if(Element.ElementType=='AND'):
        SignalsTable[Element.Output]=spAND(ELinputs)
        esw = 2 * (SignalsTable[Element.Output]) * (1 - (SignalsTable[Element.Output]))
        SA += esw
    elif(Element.ElementType=='NOT'):
        SignalsTable[Element.Output]=spNOT(SignalsTable[Element.Input[0]])
        esw = 2 * (SignalsTable[Element.Output]) * (1 - (SignalsTable[Element.Output]))
        SA += esw
    elif(Element.ElementType=='OR'):
        SignalsTable[Element.Output] = spOR(ELinputs)
        esw = 2 * (SignalsTable[Element.Output]) * (1 - (SignalsTable[Element.Output]))
        SA += esw
    elif (Element.ElementType == 'XOR'):
        SignalsTable[Element.Output] = spXOR(ELinputs)
        esw = 2 * (SignalsTable[Element.Output]) * (1 - (SignalsTable[Element.Output]))
        SA += esw
    elif (Element.ElementType == 'NAND'):
        SignalsTable[Element.Output] = spNAND(ELinputs)
        esw = 2 * (SignalsTable[Element.Output]) * (1 - (SignalsTable[Element.Output]))
        SA += esw
    elif (Element.ElementType == 'NOR'):
        SignalsTable[Element.Output] = spNOR(ELinputs)
        esw = 2 * (SignalsTable[Element.Output]) * (1 - (SignalsTable[Element.Output]))
        SA += esw
    elif (Element.ElementType == 'XNOR'):
        SignalsTable[Element.Output] = spXNOR(ELinputs)
        esw = 2 * (SignalsTable[Element.Output]) * (1 - (SignalsTable[Element.Output]))
        SA += esw
    return SA
def score(individual):
    count = 0
    for i in range(0,len(individual[0])):
        if(individual[0][i] != individual[1][i]):
            count = count + 1
    return count
Individuals = []
scoreInd = []
noInd = []
L = 2
for i in range(0,2000):
    Workload = []
    for j in range(0,L):
        array = []
        for k in range(0,20):
            array.append(float(round(random.random(),0)))
        Workload.append(testbench(array))
    Individuals.append(Workload)
    noInd.append(i)
    sc = score(Individuals[i])
    scoreInd.append(sc)
plt.bar(noInd, scoreInd,width = 1, color = ['red'])
plt.xlabel("Individuals")
plt.ylabel("Score")
plt.show()



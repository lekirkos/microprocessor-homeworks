class Element:
	ElementType= ''
	Input= []
	Output=''
list_ = open("test.txt").readlines()
start = open("test.txt").read().split()
esize=(len(list_))
elemlist=[]
temp=[]
s=[]
topinputs=[]
listl_=[]
ElementsTableSorted=[]
if(start[0]=='top_inputs'):
    topinputs=list_[0].split()
    del topinputs[0]
    #print(topinputs)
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
SignalsTable =[]
print('topinputs',topinputs)
for i in range(len(s)):
    SignalsTable.append(0)
def truthTable(n):
    if n<1:
        return [[]]
    subtable=truthTable(n-1)
    return [row + [v] for row in subtable for v in [0,1]]
y=len(topinputs)
TruthTable=truthTable(y)
#print(TruthTable)
ElementTypes=['NOT','AND','OR','XOR','NAND','NOR','XNOR']
esw=0
def spAND(inputs):
    si = 1
    for i in range(len(inputs)):
        si *= inputs[i]
    esw = 2*si*(1-si)
    print('AND Gate esw:',esw)
    return si
def spOR(inputs):
    s = 1-inputs[0]
    for i in range(1,len(inputs)):
        temp = 1-inputs[i]
        s *= temp
    s=1-s
    esw = 2*s*(1-s)
    print('OR Gate esw:', esw)
    return s
def spNAND(inputs):
    s = inputs[0]
    for i in range(1,len(inputs)):
        s *= inputs[i]
    s = 1-s
    esw = 2 * s * (1 - s)
    print('NAND Gate esw:', esw)
    return s
def spNOR(inputs):
    s = 1-inputs[0]
    for i in range(1,len(inputs)):
        temp = 1-inputs[i]
        s *=temp
    esw = 2 * s * (1 - s)
    print('NOR Gate esw:', esw)
    return s
def spNOT(inputs):
    s= 1-inputs
    esw = 2 * s * (1 - s)
    print('NOT Gate esw:', esw)
    return s
def spXOR(inputs):
    s = inputs[0]
    for i in range(1, len(inputs)):
        s = s + inputs[i] - 2 * s * inputs[i]
    esw = 2 * s * (1 - s)
    print('XOR Gate esw:', esw)
    return s
def spXNOR(inputs):
    s = inputs[0]
    for i in range(1, len(inputs)):
        s = s + inputs[i] - 2 * s * inputs[i]
    s= 1-s
    esw = 2 * s * (1 - s)
    print('XNOR Gate esw:', esw)
    return s
def process(Element):
    ELinputs=[]
    for i in range(len(Element.Input)):
        ELinputs.append(SignalsTable[Element.Input[i]])
    if(Element.ElementType=='AND'):
        SignalsTable[Element.Output]=spAND(ELinputs)
    elif(Element.ElementType=='NOT'):
        SignalsTable[Element.Output]=spNOT(SignalsTable[Element.Input[0]])
    elif(Element.ElementType=='OR'):
        SignalsTable[Element.Output] = spOR(ELinputs)
    elif (Element.ElementType == 'XOR'):
        SignalsTable[Element.Output] = spXOR(ELinputs)
    elif (Element.ElementType == 'NAND'):
        SignalsTable[Element.Output] = spNAND(ELinputs)
    elif (Element.ElementType == 'NOR'):
        SignalsTable[Element.Output] = spNOR(ELinputs)
    elif (Element.ElementType == 'XNOR'):
        SignalsTable[Element.Output] = spXNOR(ELinputs)
h=len(TruthTable)
for j in range(h):
    tt = TruthTable[j]
    for i in range(y):
        x=s.index(topinputs[i])
        SignalsTable[x]=tt[i]
    print('before',SignalsTable)
    for i in range(len(ElementsTableSorted)):
        process(ElementsTableSorted[i])
    print('after',SignalsTable)
SignalsTable[0]=0
SignalsTable[1]=0
SignalsTable[2]=0
SignalsTable[3]=0
SignalsTable[4]=0
SignalsTable[5]=0
print('before',SignalsTable)
for i in range(len(elemlist)):
    process(ElementsTableSorted[i])
    print('after',SignalsTable)
print(s)

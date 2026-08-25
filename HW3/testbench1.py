class Element:
	ElementType= ''
	Input= ''
	Output=''
a=0
b=0
c=0
d=0
e=0
f=0	
SignalsTable=[a,b,c,d,e,f]
ElementTypes=['NOT','AND','OR','XOR','NAND','NOR','XNOR']
e1 = Element()
e1.ElementType=ElementTypes[1]
e1.Input=[SignalsTable[0],SignalsTable[1]]
e1.Output=SignalsTable[4]
e2 = Element()
e2.ElementType=ElementTypes[0]
e2.Input=[SignalsTable[2]]
e2.Output=SignalsTable[5]
print('before',SignalsTable)
def spAND(input1,input2):
    s = input1*input2
    esw = 2 * s * (1 - s)
    print('AND Gate esw:', esw)
    return s
def spNOT(inputs):
    s= 1-inputs
    esw = 2 * s * (1 - s)
    print('NOT Gate esw:', esw)
    return s
def process(Element):
    if(Element.ElementType=='AND'):
        Element.Output=spAND(Element.Input[0],Element.Input[1])
    elif(Element.ElementType=='NOT'):
        Element.Output=spNOT(Element.Input[0])
process(e1)
SignalsTable[4]=e1.Output
process(e2)
SignalsTable[5]=e2.Output
e3 =Element()
e3.ElementType=ElementTypes[1]
e3.Input=[SignalsTable[4],SignalsTable[5]]
e3.Output=SignalsTable[3]
process(e3)
SignalsTable[3]=e3.Output
print('after',SignalsTable)
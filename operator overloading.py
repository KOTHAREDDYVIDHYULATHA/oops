def over():
    inp1=eval(input('enter the value:'))
    inp2=eval(input('enter the second value:'))
    if type(inp1)==type(inp2):
        if type(inp1)in(str,list,tuple,dict):
            out=[]
            for i in inp1:
                if i not in inp2:
                    out.append()
                print(out)
            else:
                if inp1<inp2:
                    inp1,inp2=inp2,inp1
                    print(inp1-inp2)
                else:
                    print(inp1-inp2)
over()
              

from drafter import *
from dataclasses import dataclass


set_website_title("Periodic stuff")
set_site_information(
    author="Xinhui",
    description="my lil program ",
    sources="Thanks to the Drafter docs and myself",
    planning=["plan.pdf", "design.pdf"],
    links=["https://github.com/That1guy12345/owo"]
)
hide_debug_information()
set_website_framed(False)




y = open("element.py")
x = y.read()
z = x.split("\n")

total = 0.0

@dataclass
class State:
    element: str
    total: float
    
    
@route
def index(state: State) ->Page:
    
    return Page(state,[
                        "Pick an element's atomic symbol:"
                        ,
                        TextBox("element")
                        ,
                        Button("Submit","calculate")
                        ,
                        "\n"
                        ,
                        "Total molecular mass: " + str(state.total)
                    ])



@route
def calculate(state: State, element: str) ->Page:
    
        
    index1 = 0
    index2 = 0
    picking = True

    index3 = 0 #the index that marks the last space character
    index4 = 0 #the index that marks the second to last space character
    # state.total = total
    

    while picking:
        
        found = False
        
        if element == "done":
            picking = False
            found = True
        
        
        for sex in z: #sex = each element
            for index, bj in enumerate(sex): #bj = each character in element info
                if bj == "(":
                    index1 = index #keeps track of where the left parenthesis is
                    
                if bj == ")":
                    index2 = index #keeps track of where the right parenthesis is
     
                if bj == " ":
                    index3 = index #marks the last space character
                    
                    for index, bj in enumerate(sex):
                        if (not index == index3) and bj == " ":
                            index4 = index #marks the second to last space character
                    
            
            if sex[index1+1:index2] == element:
                save = sex[index1+1:index2]
                found = True
                state.total = state.total + float(sex[index4+1:index3])
                                            # for example Hydrogen,
                                            # since index 4 is 18, when i subscript
                                            # it starts from behind the 18'fth character
                                            # which would ending up printing the space
                                            # along with it, which wouldn't be ideal
                                            # since im eventualyl converting these into
                                            # floats and adding them up
                                            
        if not found:
            return Page(state, [
                        "you baka pick a real element"
                        ,
                        Button("try again", "index")
                        ])
            # print(sex[index1+1:index2]) This is the Element symbol
    
        return Page(state, [
                        save + " added to your compound! do you want to keep going?"
                        ,
                        Button("keep going", "index")
                        ])




            
            
            
'''        
    if not found:
        print("you baka pick a real element >:c \n")
        # print(sex[index1+1:index2]) This is the Element symbol
        
        
print("total molecular mass: " + str(total))
'''
start_server(State("",0.0))
                
        


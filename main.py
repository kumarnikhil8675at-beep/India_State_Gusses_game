import pandas as pd
import turtle
from name import tturtle

screen=turtle.Screen()


turtle.addshape('india-outline-map.gif')
turtle.shape('india-outline-map.gif')
screen.tracer(0)
df=pd.read_csv('india.csv')

endloop=0
while  endloop!=36:
    check=True
    answer=turtle.textinput(title=f'{endloop}/35 any gusses', prompt="enter the answe")
    if answer.title()=='Exit':break
    for a in range(36):
        if answer.title()==df.loc[a]['state']:
            check=False
            endloop +=1
            s1=tturtle(df,a)
        
    if check==True:print('worng guess')
    screen.update()




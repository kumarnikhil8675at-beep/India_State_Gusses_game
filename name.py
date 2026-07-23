from turtle import Turtle

class tturtle(Turtle):
    def __init__(self,df,location):
        super().__init__()
        self.hideturtle()
        self.penup()

        new_x=df.loc[location]['x']
        new_y=df.loc[location]['y']
        self.goto(new_x,new_y)
        self.write(df.loc[location]['state'])

        self.shape('circle')
        self.shapesize(0.3,0.3)
        self.showturtle()
        
        

        
        
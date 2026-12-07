from turtle import








class Face:

    def __init__(self, xpos, ypos)
        self.size = 90
        self.cord = (xpos, ypos)
        self.nosesize = 'small'

        def setsize(self, radius):
            self.size = radius

            def draw(self):
                self.goHome()
                pensize(3)
                speed(0)
                self.drawoutline()
                self.drawEye(135)
                self.drawEye(45)
                self.drawMouth()
                self.drawNose()
                self.pensize(5)








                def goHome(self):
                    penup()
                    goto(self.coord)

                    setHeading(0)

                    def drawoutline(self):
                        penup()

                        forward(self.size)
                        left(90)

                        pendown()
                        circle(self.size)

                        self.goHome()

                        def drawEye(self, turn):
                            penup()

                            left(turn)

                            forward(self.size / 2)
                            pendown()

                            dot(self.size / 10)

                            self.goHome

                            def drawMouth(self):
                                penup()

                                right(135)

                                forward(self.size/1.7)
                                left(90)
                                pendown()


                                circle(self.size/1.7,90)
                                self.goHome

                                def drawNose(self):
                                    if self.nosesize == 'large' :
                                    dot(self.size/2, "Grey") 
                                    elif self.nosesize == 'small' :
                                        dot(self.size/6, "Grey")
                                        else :
                                             dot(self.size/4, "Grey")
                                             self.goHome()





    f1 = Face(0, 0)
    f1.draw()

    showturtle()
    done()
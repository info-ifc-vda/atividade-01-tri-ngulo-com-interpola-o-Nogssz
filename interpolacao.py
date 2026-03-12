import glfw
from OpenGL.GL import *


#A = (-0.5, 0.2)  
#B = (0.5, 0.5)   
#C = (0.3, -0.6)   

A = (-0.5, 0)  
B = (0, 0.5)   
C = (0.5, 0)   

def init():

    glClearColor(1, 1, 1, 1)

def render():
    glClear(GL_COLOR_BUFFER_BIT)
    glPointSize(1) 
    
    glBegin(GL_POINTS)
    beta = 0.0
    while beta <= 1.0:       
        alpha = 0.0
        while alpha <= 1.0:    
            peso_A = beta * (1 - alpha)
            peso_B = beta * alpha
            peso_C = 1 - beta
            px = peso_A * A[0] + peso_B * B[0] + peso_C * C[0]
            py = peso_A * A[1] + peso_B * B[1] + peso_C * C[1]
            glColor3f(peso_B, peso_A, peso_C) 
            glVertex2f(px, py)
            alpha += 0.001
        beta += 0.001
        
    glEnd()



def main():
    glfw.init() 
    window = glfw.create_window(800, 600, "Minha primeira janela OpenGL", None, None)
    glfw.make_context_current(window)
    init()
    while not glfw.window_should_close(window):
        glfw.poll_events()
        render()
        glfw.swap_buffers(window)
    glfw.terminate()



if __name__ == "__main__":
    main()

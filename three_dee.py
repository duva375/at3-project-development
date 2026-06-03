import numpy as np
import pyglet
import os
import ctypes
from pyglet.gl import *

window = pyglet.window.Window(800, 600, "3D Affine Transform Demo")

def read_shape(filename):
    with open(filename, "r") as file:
        content = file.read().strip()

    sections = content.split("]\n[")

    vertices = ast.literal_eval(sections[0] + "]")
    edges = ast.literal_eval("[" + sections[1])

    return vertices, edges

    return ([-1,-1,-1, 1,-1,-1,1, 1,-1,-1, 1,-1,-1,-1, 1, 1,-1, 1,1, 1, 1,-1, 1,1],
    [0,1,1,2,2,3,3,0,4,5,5,6,6,7,7,4,0,4,1,5,2,6,3,7])


def write_current_position(filename):
    with open(filename, "w") as file:
        file.write(str(angle) + "\n")
        file.write(str(translation))
    pass


def on_key_press(symbol, modifiers):
    global translation, angle

    if symbol == pyglet.window.key.ESCAPE:
        write_current_position("position.txt")
        pyglet.app.exit()

    if symbol == pyglet.window.key.W:
        translation[2] += 0.2
    if symbol == pyglet.window.key.S:
        translation[2] -= 0.2
    if symbol == pyglet.window.key.A:
        translation[0] -= 0.2
    if symbol == pyglet.window.key.D:
        translation[0] += 0.2
    if symbol == pyglet.window.key.Q:
        translation[1] += 0.2
    if symbol == pyglet.window.key.E:
        translation[1] -= 0.2



def transform(affine_matrix):
    '''This convenience function will convert your 4x4 affine transformation 
    matrix into the format that OpenGL expects.'''
    m_flattened = affine_matrix.flatten()
    matrix_gl = (GLfloat * 16)(*m_flattened)
    glMultMatrixf(matrix_gl)


@window.event
def on_draw():
    global angle
    global translation
    window.clear()

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(60, window.width/window.height, 0.1, 100)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    affine = (
        translation_matrix(translation[0], translation[1], translation[2])
        @ rotation_x(angle[0])
        @ rotation_y(angle[1])
        @ rotation_z(angle[2])
    )

    transform(affine)

    glBegin(GL_LINES)
    for i in edges:
        glVertex3f(
            vertices[i*3],
            vertices[i*3 + 1],
            vertices[i*3 + 2]
        )
    glEnd()


vertices, edges = read_shape("shape.txt")

angle, translation = [0,0,0],[0,0,-5]

window.on_key_press = on_key_press
glEnable(GL_DEPTH_TEST)

pyglet.app.run()
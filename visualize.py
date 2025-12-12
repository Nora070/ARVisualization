import pygame
import time

pygame.init()
pygame.font.init()

WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Activation Record Stack")

font = pygame.font.SysFont("Arial", 18)
title_font = pygame.font.SysFont("Arial", 20, bold=True)

BLUE = (44, 82, 130)
LIGHT_BLUE = (124, 169, 242)
WHITE = (240, 240, 240)
LIGHT_GREY = (230, 230, 230)
BLACK = (0, 0, 0)


#Text of programs we're are visualizing
CODE_RECT_X = 20
CODE_RECT_Y = 50
CODE_RECT_W = WIDTH * 0.35
CODE_RECT_H = HEIGHT * 0.75
CODE_FONT = pygame.font.SysFont("Courier New", 14)

# Program 1 code (fun1/fun2/fun3)
PROGRAM1_CODE = [
    "void fun1(float r) {",
    "  int s, t;",
    "  fun2(s);",
    "}",
    "",
    "void fun2(int x) {",
    "  int y;",
    "  fun3(y);",
    "}",
    "",
    "void fun3(int q) {",
    "}",
    "",
    "void main() {",
    "  float p = 2;",
    "  fun1(p);",
    "}"
]

# Program 2 code (factorial)
PROGRAM2_CODE = [
    "int factorial(int n) {",
    "  if (n <= 1)",
    "    return 1;",
    "  else",
    "    return n *",
    "      factorial(n-1);",
    "}",
    "",
    "void main() {",
    "  int value;",
    "  value =",
    "    factorial(3);",
    "}"
]

# Program 3 code (nested functions)
PROGRAM3_CODE = [
    "void main() {",
    "  var x;",
    "  void bigsub() {",
    "    var a,b,c;",
    "    void sub1() {",
    "      var a,d;",
    "      a = b + c;",
    "    }",
    "    void sub2(x) {",
    "      var b,e;",
    "      void sub3() {",
    "        var c,e;",
    "        sub1();",
    "        e = b+a;",
    "      }",
    "      sub3();",
    "      a = d + e;",
    "    }",
    "    sub2(7);",
    "  }",
    "  bigsub();",
    "}"
]


def draw_program_code(code_lines):
    """
    Draws the program code on the left side of the screen.
    Call this from your main loop before drawing activation records.
    
    Args:
        code_lines: List of strings representing lines of code
    """
    # Draw background rectangle
    pygame.draw.rect(screen, LIGHT_GREY, 
                     (CODE_RECT_X, CODE_RECT_Y, CODE_RECT_W, CODE_RECT_H))
    pygame.draw.rect(screen, BLACK, 
                     (CODE_RECT_X, CODE_RECT_Y, CODE_RECT_W, CODE_RECT_H), 2)
    
    # Draw title
    title_surface = title_font.render("Program Code", True, BLACK)
    screen.blit(title_surface, (CODE_RECT_X + 10, CODE_RECT_Y + 10))
    
    # Draw code lines
    y_offset = CODE_RECT_Y + 45
    for line in code_lines:
        text_surface = CODE_FONT.render(line, True, BLACK)
        screen.blit(text_surface, (CODE_RECT_X + 10, y_offset))
        y_offset += 20  # spacing between lines
        
        # Stop if we've filled the rectangle
        if y_offset > CODE_RECT_Y + CODE_RECT_H - 20:
            break

# class of AR that takes the values as parameters
# and then the same animation logic for every AR

class ActivationRecord:
    def __init__(self, 
                 title, 
                 function_name, 
                 parameters, 
                 local_variables,
                 return_address, 
                 dynamic_link=None, 
                 static_link=None,
                 count=0):  # Constructor to build from main
        
        self.title = title
        self.function_name = function_name
        self.parameters = parameters            
        self.local_variables = local_variables  
        self.return_address = return_address    
        self.dynamic_link = dynamic_link        
        self.static_link = static_link   
              
        self.x = WIDTH * 0.65 #x-position is fixed
        self.y = -200 #start off-screen, slide in
        self.width = 260
        self.header_height = 30
        self.line_height = 26
        self.height = self.header_height + 6 * self.line_height # number of lines will always be 6
        
        base_y = HEIGHT * 0.75
        self.target_y = base_y - count * (self.height + 10) # target y-position for animation. 10 pt gap between
                
                
    def draw(self):
        header_rect = pygame.Rect(self.x, self.y, self.width, self.header_height) #construct header as a separate rectangle
        pygame.draw.rect(screen, BLUE, header_rect)                             #draw header rectangle
        screen.blit(title_font.render(self.title, True, WHITE),                 # write title text on header
                    (self.x + 8, self.y + 5))                           

        field1_y = self.y + self.header_height #+ self.line_height
        field1_rect = pygame.Rect(self.x, field1_y, self.width, self.line_height)  #construct field1 as a separate rectangle
        pygame.draw.rect(screen, LIGHT_BLUE, field1_rect)     
        pygame.draw.rect(screen, BLUE, field1_rect, 2)          # skinny border rectangle
        screen.blit(font.render("Function Name: " + self.function_name, True, (0, 0, 0)), # write function name text on field1
            (self.x + 8, field1_y + 5))
        
        field2_y = self.y + self.header_height + self.line_height
        field2_rect = pygame.Rect(self.x, field2_y, self.width, self.line_height) 
        pygame.draw.rect(screen, LIGHT_BLUE, field2_rect)     
        pygame.draw.rect(screen, BLUE, field2_rect, 2)
        if self.parameters == None:
            self.parameters = "None"
        screen.blit(font.render("Local Parameters: " + self.parameters, True, (0, 0, 0)), # write local parameters text on field 2
            (self.x + 8, field2_y + 5))
        
        field3_y = self.y + self.header_height + 2 *self.line_height
        field3_rect = pygame.Rect(self.x, field3_y, self.width, self.line_height) 
        pygame.draw.rect(screen, LIGHT_BLUE, field3_rect)     
        pygame.draw.rect(screen, BLUE, field3_rect, 2)
        if self.local_variables == None:
            self.local_variables = "None"
        screen.blit(font.render("Local variables: " + self.local_variables, True, (0, 0, 0)), # write local variables text on field 3
            (self.x + 8, field3_y + 5))
        
        field4_y = self.y + self.header_height + 3 * self.line_height
        field4_rect = pygame.Rect(self.x, field4_y, self.width, self.line_height)  
        pygame.draw.rect(screen, LIGHT_BLUE, field4_rect)     
        pygame.draw.rect(screen, BLUE, field4_rect, 2)
        if self.dynamic_link == None:
            self.dynamic_link = "None"
        screen.blit(font.render("Dynamic Link: " + self.dynamic_link, True, (0, 0, 0)), # write dynamic link text on field 4
            (self.x + 8, field4_y + 5))
        
        field5_y = self.y + self.header_height + 4 * self.line_height
        field5_rect = pygame.Rect(self.x, field5_y, self.width, self.line_height)
        pygame.draw.rect(screen, LIGHT_BLUE, field5_rect)     
        pygame.draw.rect(screen, BLUE, field5_rect, 2)
        if self.static_link == None:
            self.static_link = "None"
        screen.blit(font.render("Static Link: " + self.static_link, True, (0, 0, 0)), # write static link text on field 5
            (self.x + 8, field5_y + 5))
        
        field6_y = self.y + self.header_height + 5 * self.line_height
        field6_rect = pygame.Rect(self.x, field6_y, self.width, self.line_height)  
        pygame.draw.rect(screen, LIGHT_BLUE, field6_rect)     
        pygame.draw.rect(screen, BLUE, field6_rect, 2)
        screen.blit(font.render("Return address: " + self.return_address, True, (0, 0, 0)), # write return address text on field 6
            (self.x + 8, field6_y + 5))
        
        
    def animate(self):
        """Slide toward target Y-position."""
        speed = 10
        if self.y < self.target_y:
            self.y += speed
            if self.y > self.target_y:
                self.y = self.target_y    
    #end of class AR    
    
    
        
'''def draw_program_1():
        """
        Draws Program 1 code (fun1/fun2/fun3) on the left side of the screen.
        """
        CODE_RECT_X = 20
        CODE_RECT_Y = 50
        CODE_RECT_W = 150
        CODE_RECT_H = 400
        
        # Draw background rectangle
        pygame.draw.rect(screen, LIGHT_GREY, 
                        (CODE_RECT_X, CODE_RECT_Y, CODE_RECT_W, CODE_RECT_H))
        pygame.draw.rect(screen, BLACK, 
                        (CODE_RECT_X, CODE_RECT_Y, CODE_RECT_W, CODE_RECT_H), 2)
        
        # Draw title
        title_surface = title_font.render("Program Code", True, BLACK)
        screen.blit(title_surface, (CODE_RECT_X + 10, CODE_RECT_Y + 10))
        
        # Code font
        code_font = pygame.font.SysFont("Courier New", 14)
        
        # Hardcoded code lines
        y_offset = CODE_RECT_Y + 45
        
        text = code_font.render("void fun1(float r) {", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 20
        
        text = code_font.render("  int s, t;", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 20
        
        text = code_font.render("  fun2(s);", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 20
        
        text = code_font.render("}", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 30
        
        text = code_font.render("void fun2(int x) {", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 20
        
        text = code_font.render("  int y;", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 20
        
        text = code_font.render("  fun3(y);", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 20
        
        text = code_font.render("}", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 30
        
        text = code_font.render("void fun3(int q) {", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 20
        
        text = code_font.render("}", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 30
        
        text = code_font.render("void main() {", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 20
        
        text = code_font.render("  float p = 2;", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 20
        
        text = code_font.render("  fun1(p);", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
        y_offset += 20
        
        text = code_font.render("}", True, BLACK)
        screen.blit(text, (CODE_RECT_X + 10, y_offset))
'''
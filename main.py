import random
import pgzrun

WIDTH=700
HEIGHT=500

count=0


shooting=Actor("shooting")
spacecraft=Actor("spacecraft")

spacecraft.pos=(350,450)

gameover=False

#enemies code
enemies=[]
# for i in range (50):
# 	bee=Actor("bee")
# 	enemies.append(bee)
# 	enemies[-1].y=random.randint(-500,0)
# 	enemies[-1].x=random.randint(0,700)


#bullets (shooting)
bullets=[]
#bullets[-1].y=enemies.y-10
#bullets[-1].x=enemies.x-10

message=""
def draw():
	screen.fill("blue")
	spacecraft.draw()

	for enemy in enemies:
		enemy.draw()

	for bullet in bullets:
		bullet.draw()

	screen.draw.text(message,(100,200), fontsize=60	)	

#shooting act
def on_key_down(key):
	if key == key.SPACE:
		bullets.append(Actor("shooting"))
		bullets[-1].x=spacecraft.x
		bullets[-1].y=spacecraft.y-30



def update():
	global enemies, bullets, gameover, message
	global count

	if keyboard.left:
		spacecraft.x-=10
		if spacecraft.x <= 50:
			spacecraft.x=50

	if keyboard.right:
		spacecraft.x+=10
		if spacecraft.x >= WIDTH-50:
			spacecraft.x=WIDTH-50

	

	for bullet in bullets:
		bullet.y=bullet.y-5

	for enemy in enemies:
		enemy.y=enemy.y+2
		if enemy.y >= HEIGHT:
			enemy.y=random.randint(-500,0)
			enemies[-1].x=random.randint(0,700)
		for bullet in bullets:
			if bullet.colliderect(enemy):
				bullets.remove(bullet)
				enemies.remove(enemy)
		if enemy.colliderect(spacecraft):
			bullets=[]
			enemies=[]
			message="Game Over"
			gameover=True
			print("hello")
	count=count+1
	if count==70 and gameover!=True:
		bee=Actor("bee")
		enemies.append(bee)
		enemies[-1].y=random.randint(-500,0)
		enemies[-1].x=random.randint(0,700)
		count=0
 
	
pgzrun.go()
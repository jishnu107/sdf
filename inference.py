import pyttsx3
from keras.models import load_model 


def inFrame(lst):
	if lst[28].visibility > 0.6 and lst[27].visibility > 0.6 and lst[15].visibility>0.6 and lst[16].visibility>0.6:
		return True 
	return False

model  = load_model("model.h5")

import cv2
import numpy as np
import mediapipe as mp
label = np.load("labels.npy")

startingpose="chicken"


holistic = mp.solutions.pose
holis = holistic.Pose()
drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
# im = cv2.imread("C:\\yogapose_final\\yoga-main\\images\\chicken.jpeg")
im = cv2.imread("C:\\Users\\malih\\Downloads\\Yogapose-silver\\Yogapose-silver\\yoga-main\\yoga-main\\images\\chicken.jpeg")


cv2.imshow("window", im)
cv2.waitKey(3000)

engine = pyttsx3.init()
engine.setProperty('rate', 145)
engine.say("try this pose")
engine.runAndWait()

while True:
	lst = []

	_, frm = cap.read()

	window = np.zeros((940,940,3), dtype="uint8")

	frm = cv2.flip(frm, 1)

	res = holis.process(cv2.cvtColor(frm, cv2.COLOR_BGR2RGB))

	frm = cv2.blur(frm, (4,4))
	if res.pose_landmarks and inFrame(res.pose_landmarks.landmark):
		for i in res.pose_landmarks.landmark:
			lst.append(i.x - res.pose_landmarks.landmark[0].x)
			lst.append(i.y - res.pose_landmarks.landmark[0].y)

		lst = np.array(lst).reshape(1,-1)

		p = model.predict(lst)
		pred = label[np.argmax(p)]

		if p[0][np.argmax(p)] > 0.75:
			print(p[0][np.argmax(p)],"score")
			print(pred,"result",startingpose)
			cv2.putText(window, pred , (180,180),cv2.FONT_ITALIC, 1.3, (0,255,0),2)


			# engine = pyttsx3.init()
			# engine.setProperty('rate', 145)
			# engine.say("Detected pose is" + pred)
			# engine.runAndWait()

			if startingpose != str(pred):
				engine = pyttsx3.init()
				engine.setProperty('rate', 145)
				engine.say("Your pose  is wrong")
				engine.runAndWait()

				if startingpose == "chicken":



					# im = cv2.imread("C:\\yogapose_final\\yoga-main\\images\\chicken.jpeg")
					im = cv2.imread("C:\\Users\\malih\\Downloads\\Yogapose-silver\\Yogapose-silver\\yoga-main\\yoga-main\\images\\chicken.jpeg")
					cv2.imshow("window", im)
					cv2.waitKey(3000)

					engine = pyttsx3.init()
					engine.setProperty('rate', 145)
					engine.say(""""Start in a standing position at the front of your mat, feet together or hip-width apart.
Distribute your weight evenly on both feet. Engage your thighs and lift your kneecaps.
Lengthen your spine, lifting through the crown of your head. Relax your shoulders and open your chest.
Bring your palms together in front of your chest, in a prayer position (Namaste).
Take a few deep breaths, focusing on grounding yourself and establishing a strong foundation.
Feel the connection between your feet and the earth, and maintain a steady and comfortable breathing rhythm.""")
					engine.runAndWait()


				elif startingpose == "ashtanga":

					# im = cv2.imread("C:\\yogapose_final\\yoga-main\\images\\ashtanga.jpeg")
					im = cv2.imread("C:\\Users\\malih\\Downloads\\Yogapose-silver\\Yogapose-silver\\yoga-main\\yoga-main\\images\\ashtanga.jpeg")
					cv2.imshow("window", im)
					cv2.waitKey(3000)

					engine = pyttsx3.init()
					engine.setProperty('rate', 145)
					engine.say(""""Start in Tadasana (Mountain Pose) at the front of your mat, with your feet together or hip-width apart.
Inhale, raise your arms overhead, palms facing each other (Upward Salute or Urdhva Hastasana).
As you exhale, hinge at your hips and bend forward, bringing your chest toward your thighs. Keep your back straight initially.
Allow your hands to come down to the mat or hang in the air, depending on your flexibility. If you can't reach the floor, you can place your hands on blocks or your shins.
Relax your neck, letting your head hang down.
Engage your quadriceps and lift your sitting bones toward the ceiling.
Hold the pose for a few breaths, feeling a stretch in your hamstrings and the back of your legs.
To come out of the pose, inhale, engage your core, and slowly roll up, stacking one vertebra at a time. Return to the upright position with your arms overhead.""")
					engine.runAndWait()




				elif startingpose == "ardhachakra":

					# im = cv2.imread("C:\\yogapose_final\\yoga-main\\images\\ardhachakra.jpeg")
					im = cv2.imread("C:\\Users\\malih\\Downloads\\Yogapose-silver\\Yogapose-silver\\yoga-main\\yoga-main\\images\\ardhachakra.jpeg")
					cv2.imshow("window", im)
					cv2.waitKey(3000)


				elif startingpose == "Dhanurasana":

					# im = cv2.imread("C:\\yogapose_final\\yoga-main\\images\\chicken.jpeg")
					im = cv2.imread("C:\\Users\\malih\\Downloads\\Yogapose-silver\\Yogapose-silver\\yoga-main\\yoga-main\\images\\chicken.jpeg")
					cv2.imshow("window", im)
					cv2.waitKey(3000)

					engine = pyttsx3.init()
					engine.setProperty('rate', 145)
					engine.say(""""Start in a standing position at the front of your mat, feet together or hip-width apart.
					Distribute your weight evenly on both feet. Engage your thighs and lift your kneecaps.
					Lengthen your spine, lifting through the crown of your head. Relax your shoulders and open your chest.
					Bring your palms together in front of your chest, in a prayer position (Namaste).
					Take a few deep breaths, focusing on grounding yourself and establishing a strong foundation.
					Feel the connection between your feet and the earth, and maintain a steady and comfortable breathing rhythm.""")
					engine.runAndWait()



			else:

				engine = pyttsx3.init()
				engine.setProperty('rate', 145)
				engine.say("Your pose  is ok")
				engine.runAndWait()

				if startingpose== "chicken":

					startingpose="ashtanga"

					# im = cv2.imread("C:\\yogapose_final\\yoga-main\\images\\ashtanga.jpeg")
					im = cv2.imread("C:\\Users\\malih\\Downloads\\Yogapose-silver\\Yogapose-silver\\yoga-main\\yoga-main\\images\\ashtanga.jpeg")
					cv2.imshow("window", im)
					cv2.waitKey(3000)

				elif startingpose=="ashtanga":

					# im = cv2.imread("C:\\yogapose_final\\yoga-main\\images\\ardhachakra.jpeg")
					im = cv2.imread("C:\\Users\\malih\\Downloads\\Yogapose-silver\\Yogapose-silver\\yoga-main\\yoga-main\\images\\ardhachakra.jpeg")
					cv2.imshow("window", im)
					cv2.waitKey(3000)


					startingpose="ardhachakra"
				elif startingpose=="ardhachakra":

					# im = cv2.imread("C:\\yogapose_final\\yoga-main\\images\\Dhanurasana.jpeg")
					im = cv2.imread("C:\\Users\\malih\\Downloads\\Yogapose-silver\\Yogapose-silver\\yoga-main\\yoga-main\\images\\Dhanurasana.jpeg")
					cv2.imshow("window", im)
					cv2.waitKey(3000)

					startingpose="Dhanurasana"
				elif startingpose=="Dhanurasana":

					# im = cv2.imread("C:\\yogapose_final\\yoga-main\\images\\chicken.jpeg")
					im = cv2.imread("C:\\Users\\malih\\Downloads\\Yogapose-silver\\Yogapose-silver\\yoga-main\\yoga-main\\images\\chicken.jpeg")
					cv2.imshow("window", im)
					cv2.waitKey(3000)

					startingpose="chicken"

				engine = pyttsx3.init()
				engine.setProperty('rate', 145)
				engine.say("try this pose "+ startingpose)
				engine.runAndWait()

		else:
			print(pred, "result")
			cv2.putText(window, pred, (180, 180), cv2.FONT_ITALIC, 1.3, (0, 255, 0), 2)




			cv2.putText(window, "Asana is either wrong not trained" , (100,180),cv2.FONT_ITALIC, 1.8, (0,0,255),3)

	else: 
		cv2.putText(frm, "Make Sure Full body visible", (100,450), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255),3)

		
	drawing.draw_landmarks(frm, res.pose_landmarks, holistic.POSE_CONNECTIONS,
							connection_drawing_spec=drawing.DrawingSpec(color=(255,255,255), thickness=6 ),
							 landmark_drawing_spec=drawing.DrawingSpec(color=(0,0,255), circle_radius=3, thickness=3))


	# window[120:700, 170:810, :] = cv2.resize(frm, (640, 480))

	cv2.imshow("window", frm)

	if cv2.waitKey(1) == 27:
		cv2.destroyAllWindows()
		cap.release()
		break
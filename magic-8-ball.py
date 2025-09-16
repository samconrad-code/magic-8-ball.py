import random
import time
answer_dict={1: "yes",
            2: "no",
            3: "maybe",
            4: "sure?",
            5: "perhaps",
            6: "absolutely not",
            7: "it's possible",
            8: "unsure.",
            9: "no doubt",
            10: "most likely",
            11: "very unlikely",
            12: "depends who's asking",
            13: "why?",
            14: "of course.",
            15: "sometimes",
            16: "ask again later.",
            17: "always",
            18: "never",
            19: "definitely.",
            20: "impossible to say."}

while True:
        question=input("\nask a question (or press ENTER to quit): ")
        answer_int=random.randint(1,20)
        if question=="":
                print("thanks for playing.")
                break
        else:
                answer=answer_dict[answer_int]
                print("please wait...")
                time.sleep(2.5)
                print(answer)
                time.sleep(1)
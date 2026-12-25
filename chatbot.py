def santa_chat(user_input):
    

        user_input = user_input.strip().lower()


        if user_input == "bye" or user_input=="goodbye" or user_input== "leave" :
            return "Santa claus : HO HO HO ! Merry Christams dont forget to leave milk and cookies for me."
            

        elif "hello" in user_input or "hey" in user_input or "hi" in user_input or "yo" in user_input:
            return "Santa claus: HO HO HO! Welcome to Santa Claus personal help line. What's on your mind"
        elif "how are you doing" in user_input or " what are you upto" in user_input:
            return "Santa claus: Busy as a reign deer! all these wishes take time to fulfill"
        elif "naughty" in user_input or "nice" in user_input:
            return "Santa claus: i have to check the list . It looks like you have been nice this year."
        elif "gift" in user_input or "presents" in user_input or "wish" in user_input or "want" in user_input or "can i have" in user_input:
            return "Santa claus: Tell me your wish and i'll make it happen but remember to be nice"
        elif "elf" in user_input or "workshop" in user_input or "north pole's workshop" in user_input:
            return "Santa claus: The elves are working hard, the toy shop is humming wrapping paper everywhere"
        elif "cookies" in user_input or "cookie" in user_input or "milk" in user_input or "glass of milk" in user_input:
            return "Santa claus: i always love a good glass of milk and cookies."
        elif "mrs claus" in user_input or "wife" in user_input :
            return "Santa claus: She is making gingerbread and making sure i wear my coat"
        elif "help" in user_input:
            return "Santa claus: ask me about the naught list / nice list, cookies, milk, elves, reindeer or your wish list"
        elif "reindeer" in user_input or "Rudolph" in user_input or "rudolph" in user_input:
            return "Santa claus: Rudolph's nose shining bright like always , helping my find the way"
        elif "where are you" in user_input or "location" in user_input or "where do you live" in user_input or "north pole" in user_input:
            return "Sanat claus: Right up at Noth pole, working with elves and watching snow fall"
        elif "real" in user_input or " are you real" in user_input:
            return " Santa claus: Yes! i am very real and talking to you right now"
        elif "How old are you" in user_input or "age" in user_input:
            return " Santa claus: HO HO HO! Older than the tallest mountain ranges"
        elif "when are you comming" in user_input or "when will you come" in user_input:
            return "Santa claus: Almost ready! will be there soon thanks to  my lovely reindeers"
        elif "HO" in user_input:
            return "Santa claus: Ho HO HO! indeed"
        elif"hackclub"in user_input:
            return "Santa claus: HO HO HO it's the best thing the whole universe"
        elif"sarvagya" in user_input:
            return "Santa claus: Yes i know him he's the hardest working elf"
        else:
            return "Santa claus: HO HO HO! The wind in the chimneys muffled that try, are you asking about gifts , reindeer, or cookies"
        




if __name__=="__main__":
    santa_chat()
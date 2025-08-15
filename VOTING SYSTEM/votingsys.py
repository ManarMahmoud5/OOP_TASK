class vote:
    def __init__(self):
        self.__candidate={}
    def add_candidate(self,name,id,symbol):
        if name in self.__candidate:
            print("the canidate id added before")
        else:
            self.__candidate[name]={"id":id,"symbol":symbol,"votes":0}
            print(f"{name} candidate is added")
    def  remove_candidate(self,name):
        if name in self.__candidate:
            del self.__candidate[name]
            print(f"candidate {name} has been removed")
        else:
            print("candidate is not found")
    def vote_to_candidate(self,name):
        if name in self.__candidate:
            self.__candidate[name]["votes"] +=1
            print(f"avote is added to {name}")      
        else:
            print(f"{name} is not on candidates list")  
    def get_votes(self,name):
        return self.__candidate[name]["votes"]          
    def display_the_winner(self):
       winner= max (self.__candidate,key=self.get_votes)
       votes = self.__candidate[winner]["votes"]
       symbol= self.__candidate[winner]["symbol"]
       print(f"the winner is {winner} whose symbol: {symbol} ,and its total votes:{votes} ")
#objects
voting= vote() 
voting.add_candidate("ali",123,"tree") 
voting.add_candidate("ahmed",456,"chair") 
voting.add_candidate("mo",600,"pen")
voting.remove_candidate("ali")
voting.vote_to_candidate("ali")
voting.vote_to_candidate("mo")
voting.vote_to_candidate("mo")
voting.vote_to_candidate("ahmed")
voting.display_the_winner()


      
            
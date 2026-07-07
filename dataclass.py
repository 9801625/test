from dataclasses import dataclass
@dataclass
class D:
    keys : list[str]
    value : list[str]
    def create(self) :
       for i in range(len(self.keys)):
           print({self.keys[i]:self.value[i]})
key = ["a","b","c"]
value = [1,2,3]
diction = D(key,value)
diction.create()
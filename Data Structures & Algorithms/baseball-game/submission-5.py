class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record=[]
        i=-1
        for op in operations:
            if op=="+":
                record.append(record[i]+record[i-1])
                i+=1
            elif op=="D":
                record.append(record[i]*2)
                i+=1
            elif op=="C":
                record.pop()
                i-=1
            else:
                record.append(int(op))
                i+=1
        return sum(record)               



        
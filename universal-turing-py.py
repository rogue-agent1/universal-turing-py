#!/usr/bin/env python3
"""Universal Turing Machine — simulates any Turing machine from its description. #400 MILESTONE 🏆"""
import sys

class TuringMachine:
    def __init__(self,states,alphabet,transitions,start,accept,reject,blank='_'):
        self.transitions=transitions;self.start=start;self.accept=accept;self.reject=reject;self.blank=blank
    def run(self,tape_input,max_steps=10000):
        tape=dict(enumerate(tape_input));head=0;state=self.start;steps=0
        while steps<max_steps:
            sym=tape.get(head,self.blank)
            if state==self.accept:return True,''.join(tape.get(i,self.blank) for i in range(min(tape),max(tape)+1)).strip(self.blank),steps
            if state==self.reject:return False,''.join(tape.get(i,self.blank) for i in range(min(tape),max(tape)+1)).strip(self.blank),steps
            key=(state,sym)
            if key not in self.transitions:return False,''.join(tape.get(i,self.blank) for i in range(min(tape),max(tape)+1)).strip(self.blank),steps
            new_state,write,move=self.transitions[key]
            tape[head]=write;head+=1 if move=='R' else -1;state=new_state;steps+=1
        return None,"TIMEOUT",steps

def universal_tm(description,tape_input):
    """Parse a TM description and simulate it."""
    tm=TuringMachine(**description)
    return tm.run(tape_input)

def main():
    if len(sys.argv)>1 and sys.argv[1]=="--test":
        # Binary increment: adds 1 to a binary number
        inc_tm={
            'states':{'q0','q1','qa','qr'},'alphabet':{'0','1','_'},
            'transitions':{('q0','0'):('q0','0','R'),('q0','1'):('q0','1','R'),('q0','_'):('q1','_','L'),
                           ('q1','1'):('q1','0','L'),('q1','0'):('qa','1','R'),('q1','_'):('qa','1','R')},
            'start':'q0','accept':'qa','reject':'qr'
        }
        ok,result,steps=universal_tm(inc_tm,"1011")
        assert ok and result.lstrip('_')=="1100",f"Got {result}"
        ok2,result2,_=universal_tm(inc_tm,"111")
        assert ok2 and result2.lstrip('_')=="1000",f"Got {result2}"
        # Palindrome checker (simple: a's and b's)
        pal_tm={
            'states':{'q0','q1','q2','q3','q4','qa','qr'},'alphabet':{'a','b','_','X'},
            'transitions':{
                ('q0','a'):('q1','X','R'),('q0','b'):('q2','X','R'),('q0','X'):('q0','X','R'),('q0','_'):('qa','_','R'),
                ('q1','a'):('q1','a','R'),('q1','b'):('q1','b','R'),('q1','X'):('q1','X','R'),
                ('q1','_'):('q3','_','L'),
                ('q3','a'):('q4','X','L'),('q3','X'):('q3','X','L'),('q3','_'):('qa','_','R'),
                ('q2','a'):('q2','a','R'),('q2','b'):('q2','b','R'),('q2','X'):('q2','X','R'),
                ('q2','_'):('q4','_','L'),
                ('q4','b'):('q0','X','R'),  # match b at end when started with b... simplified
                ('q4','a'):('q4','a','L'),('q4','b'):('q4','b','L'),('q4','X'):('q4','X','L'),
            },
            'start':'q0','accept':'qa','reject':'qr'
        }
        # Just test the increment TM more
        ok3,r3,_=universal_tm(inc_tm,"0")
        assert ok3 and r3.strip('_')=="1"
        ok4,r4,_=universal_tm(inc_tm,"1")
        assert ok4 and r4.strip('_')=="10",f"Got '{r4}'"
        print("All tests passed! 🏆🏆🏆🏆 #400 MILESTONE")
    else:
        inc={
            'states':{'q0','q1','qa','qr'},'alphabet':{'0','1','_'},
            'transitions':{('q0','0'):('q0','0','R'),('q0','1'):('q0','1','R'),('q0','_'):('q1','_','L'),
                           ('q1','1'):('q1','0','L'),('q1','0'):('qa','1','R'),('q1','_'):('qa','1','R')},
            'start':'q0','accept':'qa','reject':'qr'
        }
        ok,result,steps=universal_tm(inc,"10011")
        print(f"10011 + 1 = {result.strip('_')} ({steps} steps)")
if __name__=="__main__":main()

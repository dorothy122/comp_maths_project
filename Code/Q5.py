import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import label, sum, histogram
import matplotlib as mpl
import math

plt.rcParams.update({'font.size':12})

def generateMaterial(L,p):

    #genderates the field of sites
    board=np.random.rand(L,L)
    #returns the board of  sites which are activeted
    m=board<p #from page 25
    

    lw, num = label(m) #Labels the clusters, from page 26


    #creates a dictionary of with each cluster and its size 
    boardValues , boardCounts=np.unique(lw, return_counts=True)

    bvDict=dict(zip(boardValues,boardCounts))



    

   
    return bvDict




def addDictionaries(d1,d2):
     retD=d1
     for k in d2.keys():
          if k in d1:
               retD[k]+=d2[k]
          else:
               retD[k]=d2[k]

     return retD
    



def bining(d:dict, binValues:list):
    retDict={b:0 for b in binValues }

    for k,v in d.items():


       closest = sorted({x:  abs(k-x) for x in binValues}.items(), key=lambda item:item[1])[0][0]

       retDict[closest]+=v

    return retDict

        



def simulate(LValue,Pvalues,binNumber=10,simNumber=1000):
    for Pvalue in Pvalues:
        simValues={}
        for _ in range(simNumber):
            dic= generateDict(LValue,Pvalue)

           

            addDictionaries(simValues,dic)

        #simValues= bining(simValues, [x for x in range(0,max(simValues.keys()),1)])
        ma=3.0
       
        



        retdict=dict( sorted(simValues.items()))

        
        
        
        n=np.array(list( retdict.keys()))
        divisor=(LValue**2*simNumber)
        v=np.array([v/divisor for v in retdict.values()])
        v=v*n**2.05

        n=n*abs(Pvalue-0.59275)**(1/0.4)

        nd=dict(zip(n,v))


        
       

        
        

        nd={a:b for a,b in nd.items() if b>0.001 and math.log10(b)<0.1  }


        mn=min(nd)
        distance=(min(3.0,max(nd))- mn)

        bins=[mn+(distance+1)**(i/(binNumber-1))-1  for i in range(binNumber)]

        
        nd=bining(nd,bins)

        nd={u:v for u,v in nd.items() if v>0.0001}

         

        
        plt.loglog(nd.keys(),nd.values(),lw=3)
        #plt.loglog(nd.keys(),nd.values(),label= f"p= {Pvalue}")

    plt.xlabel("$log_{10}(s|p-p_c|^{1/σ }$")
    plt.ylabel("$log_{10}(n(s,p)s^τ)$")
    plt.legend()
    plt.show()

    
   

def generateDict(L,p):
    m=generateMaterial(L,p)
    retdict={}
    for k,v in m.items():
        if v in retdict:
            retdict[v]+=1
        else:
            retdict[v]=1

    retdict=dict( sorted(retdict.items()))
    return retdict



simulate(1000,[0.45,0.5,0.54,0.57,0.58],simNumber=100,binNumber=32)
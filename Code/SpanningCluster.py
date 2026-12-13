import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import label, sum, histogram
import matplotlib as mpl
areaImg=0
import math

# does the actual percolation simulation
def generateMaterial(L,p):
    global areaImg
    board=np.random.rand(L,L)
    m=board<p #from page 25 (decides which sites are occupied)



    lw, num = label(m) #Labels the clusters, from page 26

    # determine size of each cluster
    boardValues , boardCounts=np.unique(lw, return_counts=True)
    bvDict=dict(zip(boardValues,boardCounts))

    # find spanning clusters (span contains the labels of these clusters)
    span=np.union1d(np.intersect1d(lw[:,0],lw[:,-1]), np.intersect1d(lw[0,:],lw[-1,:]))
    span=[x for x in span if x != 0]


    # determine area of each cluster
    area = sum(m, lw, index=np.arange(lw.max() + 1)) 

    # label each site with the area of its cluster
    areaImg=area[lw]
    if len(span)!=0: 

        return bvDict[span[0]] 
    return 0
    

# join 2 dictionaries by adding values with the same key
def addDictionaries(d1,d2):
     retD=d1
     for k in d2.keys():
          if k in d1:
               retD[k]+=d2[k]
          else:
               retD[k]=d2[k]

     return retD
    
          

# performs many similations using generateMaterial() 
def simulate(LValue,Pvalue,simNumber=1000):
    simValues=[]
    for _ in range(simNumber):
        mat= generateMaterial(LValue,Pvalue)

        simValues.append(mat)

    return np.array(simValues)


# groups values into categories
# l = the values to be grouped
# binValues = the category values to be grouped around
def bining(l:list, binValues:list):
    retDict={b:0 for b in binValues }

    for i in l:

       closest = sorted({x:  abs(i-x) for x in binValues}.items(), key=lambda item:item[1])[0][0]

       retDict[closest]+=1

    return retDict


# plot graphs to investigate how probabilities change as p changes
def plotSim(L,S=100):

    spanClusProb=[]
    siteSpanProb=[]

    # generate 100 p values 
    ran=[x/100 for x in range(100)]
    for p in ran:
        # calculate prob a spanning cluster exits and prob a site belongs to a spanning cluster 
        data=getInfo(L,p,S,printDetails=False)
        spanClusProb.append(data[0])
        siteSpanProb.append(data[1])

    return [spanClusProb, siteSpanProb, ran]



    # plt.plot(ran,spanClusProb)

    # plt.ylabel("Spaning Cluster probability $s$")
    # plt.xlabel("$p$")
    # title=f"Plot of spanning cluster probability as a function of p based on {S} simulations, on an {L}x{L} grid" 
    # plt.title(title)
    # plt.show()


    # plt.plot(ran,siteSpanProb)
    
    # plt.ylabel("$P(p,L)$")
    # plt.xlabel("$p$")
    # title=f"Plot of the probability that a site belongs to the spaning cluster as a function of p, based on {S} simulations, on an {L}x{L} grid" 
    # plt.title(title)
    # plt.show()

    
    


# calculates probabaility a spanning cluster exists and the probability a site belongs to a spanning cluster
def getInfo(L,P,S=100,printDetails=True):
    data= simulate(L,P,S)
    numOfZeros=len([x for x in data if x==0])
    nonZeros=[x for x in data if x !=0]
    if printDetails:
        print(f"Probability of a spanning cluster: {1-(numOfZeros/S)}")
        print(f"Probability that a site belongs a spanning cluster: {np.average(data)/L**2}")
    return [1-(numOfZeros/S),np.average(data)/L**2]


# plot both probabilities for for many L
def plotVaryL(S):
    # generate probabilities for different L values
    LVals = [8,16,32,64]

    spanClusProbVals = []
    siteSpanProbVals = []

    for L in LVals:
        data = plotSim(L,S)
        spanClusProbVals.append(data[0])
        siteSpanProbVals.append(data[1])

    # plot spanClusProb
    pVals = data[2]
    #lineStyles = ['-', '-.', '--', ':']

    for i in range(len(LVals)):
        L = LVals[i]
        plt.plot(pVals, spanClusProbVals[i], label=f"L = {L}")

    plt.xlabel("Occupation probability, p")
    plt.ylabel(r"$\Pi(p,L)$")
    plt.title(r"Spanning Probability $\Pi(p,L)$ for different LxL grids")
    plt.grid()
    plt.legend()
    plt.show()

    # plot siteSpanProb 
    for i in range(len(LVals)):
        L = LVals[i]
        plt.plot(pVals,siteSpanProbVals[i], label=f"L = {L}")
        # linestyle=lineStyles[i]
    plt.xlabel("Occupation Probability, p")
    plt.ylabel(r"$P(p,L)$")
    plt.title(r"Spanning Cluster Density $P(p,L)$ for different LxL grids")
    plt.grid()
    plt.legend()
    plt.show()
    

# compare to exact values
def compareExact(S):
    simulated = plotSim(2,S)
    simSpanClusProb = simulated[0]
    simSiteSpanProb = simulated[1]
    pVals = simulated[2]

    # generate exact vals 
    exactSpanClusProb = []
    exactSiteSpanProb = []
    for p in pVals:
        p = float(p)
        spanClusProb = 4*(p**2)*(1-p)**2 + 4*(p**3)*(1-p) + p**4
        exactSpanClusProb.append(spanClusProb)

        siteSpanProb = 2*p**2 - p**3
        exactSiteSpanProb.append(siteSpanProb)


    # plot 
    plt.plot(pVals, simSpanClusProb, label="Simulated Probability")
    plt.plot(pVals,exactSpanClusProb, label="Exact Probability")
    plt.xlabel("Probability Occupied, p")
    plt.ylabel(r"\Pi(p,L)")
    plt.title("Exact and Simulated Spanning Probability for a 2x2 Grid")
    plt.legend()
    plt.grid()
    plt.show()

    plt.plot(pVals,simSiteSpanProb, label="Simulated Probability")
    plt.plot(pVals,exactSiteSpanProb,label="Exact Probability")
    plt.xlabel("Probability Occupied, p")
    plt.ylabel(r"P(p,L)")
    plt.title("Exact and Simulated Spanning Cluster Density for a 2x2 Grid")
    plt.legend()
    plt.grid()
    plt.show()







compareExact(1000)

#plotVaryL(1000)

#plotSim(25,1000)
#L size of grid, S number of simulations


# prob spanning cluster = 1 - prob no spanning cluster 
# prob no spanning cluster = num simulations with no spanning clusters / total simulations

# prob a site belongs to a spanning cluster = average spanning cluster size / total number of sites 


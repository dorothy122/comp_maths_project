import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import measurements
from scipy.stats import linregress

# From the book (page 25)
L = 1000 # as theoretical predicitions are made when L is large
P = np.array([0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9])
M = 10000

averageClusterSizes = np.ones(len(P), dtype=float)
charClusterSize = np.ones(len(P), dtype=float)


for i in range(len(P)):
    p = P[i] # vary p

    clusterSizes = []
    averageSize = 0

    # generate many realisations for that p
    for n in range(0,M):
        z = np.random.rand(L,) # generate LxL random numbers between 0 and 1
        m = z<p # checks if each num in z < p (True = occupied, False = unoccupied)

        # find clusters (page 6)
        lw, num = measurements.label(m)
        area = measurements.sum(m,lw,index=np.arange(lw.max() + 1))
        areaImg = area[lw]

        # store all cluster sizes
        area = area[1:,]
        for num in area:
            clusterSizes.append(int(num))


    # determine frequency of each cluster size
    maximum = max(clusterSizes)
    freqClusterSize = np.zeros(maximum, dtype=int)
    for num in clusterSizes:
        freqClusterSize[num-1] = freqClusterSize[num-1] + 1


    # find cluster number density estimates
    clusterNumDensity = np.zeros(maximum, dtype=float)
    for s in range(0,maximum):
        density = freqClusterSize[s]/(M*L)
        clusterNumDensity[s] = density

        # part of average cluster size calc
        averageSize = averageSize + ((s+1)*(s+1)*density) #edited because array indexing vs cluster size scale

    # finish average cluster size calc
    averageSize = averageSize / p
    averageClusterSizes[i] = averageSize

    #################
    # plot results  #
    #################

    xs = np.arange(1, L+1) # adjusted for large L
    clusterNumDensity = np.pad(clusterNumDensity, (0, max(0, L - len(clusterNumDensity))))

    # remove zeros
    valid = clusterNumDensity > 0
    xsValid = xs[valid]
    densityValid = clusterNumDensity[valid]

    # numerical values of p(0.1,...,0.9)
    line, = plt.plot(xsValid, np.log(densityValid), 'o', markersize=2, label=f'p = {p}') # changed to points like in book examples

    # adding theoretical value (1-p)^2p^s to graphs for easy comparison
    logTheoretical = 2*np.log(1-p) + xsValid*np.log(p)
    plt.plot(xsValid, logTheoretical, linestyle='-', color='black', linewidth=1)

    # fit linear regression for characteristic cluster size
    # https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.linregress.html
    slope, intercept, r, q, se = linregress(xsValid, np.log(densityValid))
    plt.plot(xsValid, slope*xsValid + intercept, linestyle='--', color=line.get_color())
    charClusterSize[i] = -1/slope # calc + store characteristic cluster size

plt.xlabel("Cluster Size")
plt.ylabel("Cluster Number Density (log)")
plt.plot([], [], 'k-', label='Theoretical') # added theoretical key
plt.plot([], [], 'k--', label='Linear Regression')
plt.title("Cluster Number Density")
plt.legend()
plt.savefig("ClusterNumberDensity.png")
plt.show()

## average cluster size
plt.plot(P,averageClusterSizes, 'o', label='numerical value')

# theoretical value
theoreticalACsize = (1+P)/(1-P)
plt.plot(P,theoreticalACsize, '-', color='black', label='theoretical value')

plt.xlabel("p")
plt.ylabel("Average Cluster Size")
plt.title("Average Cluster Size")
plt.legend()
plt.savefig("AverageClusterSize.png")
plt.show()

## average cluster size exponent
x = np.log(1-P)
y = np.log(averageClusterSizes)
plt.plot(x,y)

slope,intercept,r,q,se = linregress(x,y)
plt.plot(x, slope*x + intercept, '--', label='Linear Regression')

plt.xlabel("log(1-p)")
plt.ylabel("log(Average Cluster Size)")
plt.title("Average Cluster Size Exponent")
plt.legend()
plt.savefig("AverageClusterSizeExponent.png")
plt.show()

PcExponent = -slope
print("Average Cluster Size Exponent: ", PcExponent)

#############################
## Characteristic cluster size

print("characteristic cluster size: ",charClusterSize)

y = np.log(charClusterSize)
plt.plot(x, y)
# find exponent
slope, intercept, r, q, se = linregress(x,y)
plt.plot(x, slope*x+ intercept, '--')

plt.ylabel("log(Characteristic Cluster Size)")
plt.xlabel("log(1 - p)")
#plt.xscale("log")
#plt.yscale("log")
plt.title("Charcteristic Cluster Size Exponent")
plt.savefig("CharacteristicClusterSizeExponent.png")
plt.show()

vExponent = -slope
print("exponent: ", vExponent)

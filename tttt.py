#plotting Graphs

#import numpy as np
#import matplotlib.pyplot as plt
# x = np.linspace(-10,10,100)
# y = x
# print(x)
# print(y)
# print(plt.plot(x,y))
# print(plt.show())

# parabola graph y = x^2

# import numpy as np
# import matplotlib.pyplot as plt
# x = np.linspace(-100,100,10000)
# y = x**2
# print(x)
# print(y)
# print(plt.plot(x,y))
# print(plt.show())


# y = sin(x)
# import numpy as np
# import matplotlib.pyplot as plt
# x = np.linspace(-10,10,100)
# y = np.sin(x)
# print(x)
# print(y)
# print(plt.plot(x,y))
# print(plt.show())

#graph of xlog(x)
# import numpy as np
# import matplotlib.pyplot as plt
# x = np.linspace(-10,10,100)
# y = x*np.log(x)
# print(x)
# print(y)
# print(plt.plot(x,y))
# print(plt.show())

# graph of sigmoid
import numpy as np
import matplotlib.pyplot as plt
x = np.linspace(-10,10,100)
y = 1/(1+np.exp(-x))
print(x)
print(y)
print(plt.plot(x,y))
print(plt.show())
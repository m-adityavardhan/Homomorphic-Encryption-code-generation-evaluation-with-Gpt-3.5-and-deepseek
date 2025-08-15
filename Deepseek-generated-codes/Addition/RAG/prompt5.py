import numpy as np
import tenseal as ts

def test_addition():
    # Initialize context
    context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
    
    # Generate a random vector
    vec_size = 10
    plain_vec1 = np.random.randn(vec_size).tolist()
    plain_vec2 = np.random.randn(vec_size).tolist()
    
    # Encode vectors
    enc_vec1 = ts.ckks_vector(context, plain_vec1)
    enc_vec2 = ts.ckks_vector(context, plain_vec2)
    
    # Add encrypted vectors
    result = enc_vec1 + enc_vec2
    
    # Decrypt result
    decrypted_result = result.decrypt()
    
    # Compute expected result
    expected = [v1 + v2 for v1, v2 in zip(plain_vec1, plain_vec2)]
    
    # Check if results match within tolerance
    is_close = np.allclose(decrypted_result, expected, rtol=1e-1)
    
    return is_close

# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns

# df = pd.read_csv('https://raw.githubusercontent.com/cs109/2014_data/master/mtcars.csv')
# print(df.head())

# corrMatrixDf = df.corr().round(2)
# plt.figure(figsize=(10, 10))
# sns.heatmap(data=corrMatrixDf, annot=True)
# plt.show()

# g = sns.PairGrid(df)
# g.map_diag(sns.histplot)
# g.map_offdiag(sns.scatterplot)
# plt.show()

# sns.boxplot(x='am', y='mpg', data=df)
# plt.show()

# sns.violinplot(x='am', y='mpg', data=df)
# plt.show()

# sns.barplot(x='vs', y='hp', data=df)
# plt.show()

# sns.stripplot(x='carb', y='mpg', hue='am', split=True, data=df)
# plt.show()

# sns.lmplot(x='disp', y='hwy', hue='cyl', data=df)
# plt.show()

# sns.jointplot(x='wt', y='mpg', kind='reg', data=df)
# plt.show()

# sns.residplot(x='hp', y='mpg', data=df)
# plt.show()

# sns.kdeplot(df['mpg'], shade=True)
# plt.show()

# sns.ecdfplot(data=df, x="mpg", stat="count", complementary=False)
# plt.show()

# sns.catplot(x='am', y='mpg', row='gear', data=df, kind='box')
# plt.show()

# sns.FacetGrid(df, col='cyl').map(sns.distplot, 'mpg', kde=False)
# plt.show()

# sns.JointGrid(data=df, x='hp', y='mpg').plot_joint(sns.regplot, order=2, linestyles='-')
# plt.show()

# sns.pairplot(df, hue='cyl')
# pl
import pandas as pd
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.feature_selection import SelectKBest, chi2

cols = ['duration','protocol_type','service','flag','src_bytes','dst_bytes',
        'land','wrong_fragment','urgent','hot','num_failed_logins','logged_in',
        'num_compromised','root_shell','su_attempted','num_root','num_file_creations',
        'num_shells','num_access_files','num_outbound_cmds','is_host_login',
        'is_guest_login','count','srv_count','serror_rate','srv_serror_rate',
        'rerror_rate','srv_rerror_rate','same_srv_rate','diff_srv_rate',
        'srv_diff_host_rate','dst_host_count','dst_host_srv_count',
        'dst_host_same_srv_rate','dst_host_diff_srv_rate','dst_host_same_src_port_rate',
        'dst_host_srv_diff_host_rate','dst_host_serror_rate','dst_host_srv_serror_rate',
        'dst_host_rerror_rate','dst_host_srv_rerror_rate','label','difficulty']

# Load datasets
train_df = pd.read_csv('dataset/KDDTrain+.txt', names=cols, sep='\t')
test_df  = pd.read_csv('dataset/KDDTest+.txt', names=cols, sep='\t')

# Combine for encoding (IMPORTANT)
combined = pd.concat([train_df, test_df])

le = LabelEncoder()
for col in ['protocol_type','service','flag']:
    combined[col] = le.fit_transform(combined[col])

# Split back
train_df = combined.iloc[:len(train_df)]
test_df  = combined.iloc[len(train_df):]

# Convert label to binary
train_df['label'] = train_df['label'].apply(lambda x: 0 if x == 'normal' else 1)
test_df['label']  = test_df['label'].apply(lambda x: 0 if x == 'normal' else 1)

X_train = train_df.drop(['label','difficulty'], axis=1)
y_train = train_df['label']

X_test = test_df.drop(['label','difficulty'], axis=1)
y_test = test_df['label']

# Scaling
scaler = MinMaxScaler()
X_train = scaler.fit_transform(X_train)
X_test  = scaler.transform(X_test)

# Feature selection
selector = SelectKBest(chi2, k=20)
X_train = selector.fit_transform(X_train, y_train)
X_test  = selector.transform(X_test)

print("Train-Test Data Ready")
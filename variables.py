# GLOBAL VARIABLES
IMG_SIZE = 128

# SLICES RANGE (for predicted segmentation & original one / ground truth)
VOLUME_START_AT = 0
VOLUME_SLICES = 155

# Specify path of our BraTS2020 dataset directory
# Local usage
#data_path = "/brats20-dataset-training-validation/BraTS2020_TrainingData/MICCAI_BraTS2020_TrainingData"
# best_weights_path = 'weights/model_.26-0.025329.m5'

# AI Deploy usage
data_path = "workspace/brats20-dataset-training-validation/brats20-dataset-training-validation/BraTS2020_TrainingData/MICCAI_BraTS2020_TrainingData"
model_path = 'workspace/model/model_14_04_2024_2.h5'
best_weights_path = 'workspace/weights/model_weights.h5'

# Sorted list of our test patients (patients that have not been used for the model training part)
# samples_test = sorted(samples_test)
samples_test = [
        'BraTS20_Training_001', 'BraTS20_Training_002', 'BraTS20_Training_003', 'BraTS20_Training_004',
        'BraTS20_Training_005', 'BraTS20_Training_006', 'BraTS20_Training_007', 'BraTS20_Training_008',
        'BraTS20_Training_009', 'BraTS20_Training_010', 'BraTS20_Training_011', 'BraTS20_Training_012',
        'BraTS20_Training_013', 'BraTS20_Training_014', 'BraTS20_Training_015', 'BraTS20_Training_016',
        'BraTS20_Training_017', 'BraTS20_Training_018', 'BraTS20_Training_019', 'BraTS20_Training_020',
        'BraTS20_Training_021', 'BraTS20_Training_022', 'BraTS20_Training_023', 'BraTS20_Training_024',
        'BraTS20_Training_025', 'BraTS20_Training_026', 'BraTS20_Training_027', 'BraTS20_Training_028',
        'BraTS20_Training_029', 'BraTS20_Training_030', 'BraTS20_Training_031', 'BraTS20_Training_032',
    ]

# Add a Random patient choice to this list
samples_test.insert(0, "Random patient")

# Dictionary which links the modalities to their file names in the database
modalities_dict = {
    '_t1.nii': 'T1',
    '_t1ce.nii': 'T1CE',
    '_t2.nii': 'T2',
    '_flair.nii': 'FLAIR'}


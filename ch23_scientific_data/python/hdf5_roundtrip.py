"""Chapter 23 - HDF5 round-trip with metadata (requires h5py)."""
import numpy as np, h5py

if __name__ == "__main__":
    T = np.random.rand(50, 50)
    with h5py.File('field.h5', 'w') as f:
        d = f.create_dataset('temperature', data=T, compression='gzip')
        d.attrs['units'] = 'K'
        f.attrs['alpha'] = 1.0
    with h5py.File('field.h5', 'r') as f:
        T2 = f['temperature'][:]
        units = f['temperature'].attrs['units']
        alpha = f.attrs['alpha']
    print(f"round-trip exact: {np.array_equal(T, T2)}  units={units}  alpha={alpha}")

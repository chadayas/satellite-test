import xarray as xr
import s3fs 
import matplotlib.pyplot as plt


# Need to grab 20 files, which equals an hour of 
# satellite data for testing


def get_data(file_path, sample=1):
    try:
        s3 = s3fs.S3FileSystem(anon=True)
        path = s3.ls(file_path)
        nc_files = [f's3://{f}' for f in path]
        nc_files = nc_files[:sample]
        print('files loaded: ', nc_files) 
        

        ds = [xr.open_dataset(f, 
                               engine='h5netcdf', 
                               chunks={},
                               backend_kwargs={
                               'storage_options' : {
                               'anon' : True
                               }
                              }) for f in nc_files[:sample]]
        
        print('load was successful')
        return ds
    except Exception as e:
        print(f'load was unsuccessful: {e}')


path =r's3://noaa-goes18/ABI-L1b-RadC/2025/259/00/'
ds = get_data(path, sample=3)

first = ds[0]
print(first.Rad)



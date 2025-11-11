import os
import numpy as np
from PIL import Image
import pydicom
from pydicom.dataset import Dataset, FileDataset
from pydicom.uid import UID
from pydicom.dataelem import DataElement
import datetime
import io

def png_to_dicom(image_folder):
    png_files = sorted([f for f in os.listdir(image_folder) if f.endswith(".png")])
    print(f"Found {len(png_files)} PNG files")
    
    volume_3d = []
    for png_file in png_files:
        img_path = os.path.join(image_folder, png_file)
        img = Image.open(img_path).convert("L")
        volume_3d.append(np.array(img))
    
    volume_array = np.array(volume_3d)
    print(f"Created 3D volume with shape: {volume_array.shape}")
    
    file_meta = Dataset()
    file_meta.MediaStorageSOPClassUID = UID("1.2.840.10008.5.1.4.1.1.2")
    file_meta.TransferSyntaxUID = UID("1.2.840.10008.1.2.1")
    file_meta.MediaStorageSOPInstanceUID = UID("1.2.3.4.5.6.7.8.9")
    file_meta.ImplementationClassUID = UID("1.2.3.4")
    
    middle_slice = volume_array[len(volume_array) // 2]
    
    ds = FileDataset("output.dcm", {}, file_meta=file_meta, preamble=b"\x00" * 128)
    
    ds.PatientName = "Test^Patient"
    ds.PatientID = "12345"
    ds.StudyDate = datetime.datetime.now().strftime("%Y%m%d")
    ds.StudyTime = datetime.datetime.now().strftime("%H%M%S")
    ds.StudyDescription = "PNG to DICOM Conversion"
    ds.Modality = "CT"
    
    ds.Rows = volume_array.shape[1]
    ds.Columns = volume_array.shape[2]
    ds.SamplesPerPixel = 1
    ds.PhotometricInterpretation = "MONOCHROME2"
    ds.BitsAllocated = 8
    ds.BitsStored = 8
    ds.HighBit = 7
    ds.PixelRepresentation = 0
    ds.SOPClassUID = UID("1.2.840.10008.5.1.4.1.1.2")
    ds.SOPInstanceUID = UID("1.2.3.4.5.6.7.8.9")
    
    ds.PixelSpacing = ["1.0", "1.0"]
    ds.SliceThickness = "1.0"
    
    pixel_data = DataElement(0x7fe00010, "OB", middle_slice.tobytes())
    ds.add(pixel_data)
    
    buffer = io.BytesIO()
    pydicom.dcmwrite(buffer, ds, write_like_original=False)
    dicom_bytes = buffer.getvalue()
    
    print(f"Successfully created DICOM data: {len(dicom_bytes)} bytes")
    print("DICOM metadata:")
    print(f"  Patient: {ds.PatientName}")
    print(f"  Modality: {ds.Modality}")
    print(f"  Image size: {ds.Rows}x{ds.Columns}")
    print(f"  Date: {ds.StudyDate}")
    print(f"  Time: {ds.StudyTime}")
    
    return dicom_bytes

if __name__ == "__main__":
    dicom_data = png_to_dicom("images")
    filename = 'test.dicom'
    with open(filename, "wb") as f:
        f.write(dicom_data)
    print(f"PNG to DICOM conversion completed! Generated {len(dicom_data)} bytes of DICOM data.")

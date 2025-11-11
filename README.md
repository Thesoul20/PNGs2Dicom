# PNG to DICOM Converter

This project converts PNG image series into DICOM files compatible with 3DSlicer and other medical imaging software.

## Overview

The converter takes a series of PNG files from the `images/` directory and converts them into a complete DICOM series that can be imported into 3DSlicer for 3D visualization and analysis.

## Requirements

- Python 3.8+
- Required packages:
  - `numpy`
  - `Pillow` (PIL)
  - `pydicom`
- Virtual environment setup with `uv`

## Installation

\`\`\`bash
# Install dependencies using uv
uv sync
\`\`\`

## Usage

1. Place your PNG image series in the `images/` directory
2. Run the converter:

\`\`\`bash
uv run python main.py
\`\`\`

3. The generated DICOM files will be saved to `3dslicer_compatible/`

## Input Requirements

- **Image Format**: PNG files
- **Image Type**: Grayscale (8-bit)
- **Naming Convention**: Any PNG files (sorted numerically)
- **Location**: `images/` directory

## Output Structure

The converter generates:

- **Output Directory**: `3dslicer_compatible/`
- **File Format**: Individual DICOM files (one per PNG)
- **Naming**: `slice_000.dcm`, `slice_001.dcm`, etc.
- **DICOM Standard**: CT Image Storage (1.2.840.10008.5.1.4.1.1.2)

## DICOM Metadata

### Patient Information
- **Patient Name**: Test^Patient
- **Patient ID**: 12345

### Study Information
- **Study Description**: PNG to DICOM Conversion
- **Modality**: CT
- **Study Instance UID**: Auto-generated (consistent across series)
- **Series Instance UID**: Auto-generated (consistent across series)

### Image Information
- **Photometric Interpretation**: MONOCHROME2
- **Bits Allocated**: 8
- **Bits Stored**: 8
- **Pixel Representation**: 0 (unsigned integers)

### Spatial Information (Critical for 3DSlicer)
- **Pixel Spacing**: [1.0, 1.0] mm
- **Slice Thickness**: 1.0 mm
- **Image Position Patient**: [0.0, 0.0, z_position] for each slice
- **Image Orientation Patient**: [1.0, 0.0, 0.0, 0.0, 1.0, 0.0] (standard axial)

### Display Parameters
- **Window Center**: 128
- **Window Width**: 256
- **Rescale Intercept**: 0
- **Rescale Slope**: 1

## 3DSlicer Import Instructions

1. **Open 3DSlicer**
2. **Import DICOM Files**:
   - Click "Add Data" → "DICOM Files" or use the DICOM module
   - Navigate to and select the `3dslicer_compatible/` directory
   - Click "Import"
3. **Load as Volume**:
   - In the DICOM browser, select the imported series
   - Click "Load" to create the 3D volume
4. **Visualization**:
   - The volume should appear in the 3D viewer as a complete 3D object
   - Use slice viewers to examine individual slices

## Current Generation

### Source Images
- **Input Files**: 14 PNG files
- **File Names**: 0.png, 1.png, 2.png, 3.png, 4.png, 5.png, 6.png, 7.png, 8.png, 9.png, 10.png, 11.png, 12.png, 13.png
- **Volume Dimensions**: 14 slices × 59 pixels × 54 pixels
- **Total Voxels**: 44,604

### Generated DICOM Files
- **Output Directory**: `3dslicer_compatible/`
- **Number of Files**: 14 DICOM files
- **File Size**: 4,160-4,164 bytes each (including metadata + 3,186 bytes pixel data)
- **File Names**: `slice_000.dcm` through `slice_013.dcm`

### Study/Series Identifiers
- **Study UID**: 1.2.826.0.1.3680043.8.498.40786200272158359569668255954241120013
- **Series UID**: 1.2.826.0.1.3680043.8.498.34320884232071363771808581471916491446

## File Correspondence

| DICOM File | Source PNG | Slice Position (mm) |
|------------|------------|-------------------|
| slice_000.dcm | 0.png | 0.0 |
| slice_001.dcm | 1.png | 1.0 |
| slice_002.dcm | 2.png | 2.0 |
| slice_003.dcm | 3.png | 3.0 |
| slice_004.dcm | 4.png | 4.0 |
| slice_005.dcm | 5.png | 5.0 |
| slice_006.dcm | 6.png | 6.0 |
| slice_007.dcm | 7.png | 7.0 |
| slice_008.dcm | 8.png | 8.0 |
| slice_009.dcm | 9.png | 9.0 |
| slice_010.dcm | 10.png | 10.0 |
| slice_011.dcm | 11.png | 11.0 |
| slice_012.dcm | 12.png | 12.0 |
| slice_013.dcm | 13.png | 13.0 |

## Important Notes

### Image Naming

The converter sorts PNG files alphabetically, not numerically. This means:
- Files are now processed in correct numerical order: 0.png, 1.png, 2.png, 3.png, 4.png, 5.png, 6.png, 7.png, 8.png, 9.png, 10.png, 11.png, 12.png, 13.png.
- Ensure your files are named appropriately for the desired slice order

### 3DSlicer Compatibility

The generated DICOM files include all necessary metadata for 3DSlicer:
- Consistent Study and Series UIDs across all slices
- Proper spatial positioning information
- Standard CT image format
- Complete pixel data with correct dimensions

### Spatial Resolution

- **In-plane resolution**: 1.0 mm × 1.0 mm per pixel
- **Slice thickness**: 1.0 mm
- **Total volume extent**: 13 mm in z-direction
- **Physical dimensions**: 54 mm × 59 mm × 13 mm

## Troubleshooting

### Files Not Loading in 3DSlicer

1. **Check File Integrity**:
   - Ensure all DICOM files are present in the output directory
   - Verify file sizes are consistent

2. **Verify Metadata**:
   - All files should have the same Study and Series UIDs
   - ImagePositionPatient should have sequential z-coordinates

3. **Import Process**:
   - Import the entire directory, not individual files
   - Ensure 3DSlicer recognizes the files as a single series

### Common Issues

- **Incorrect slice order**: Check PNG file naming convention
- **Missing slices**: Ensure all PNG files are present and readable
- **Display issues**: Adjust window/center values in 3DSlicer

## Technical Details

### DICOM Conformance

- **SOP Class UID**: 1.2.840.10008.5.1.4.1.1.2 (CT Image Storage)
- **Transfer Syntax UID**: 1.2.840.10008.1.2.1 (Explicit VR Little Endian)
- **Implementation Class UID**: 1.2.3.4

### Pixel Data

- **Data Type**: 8-bit unsigned integers
- **Byte Order**: Little Endian
- **Compression**: None (raw pixel data)

## License

This converter is provided as-is for educational and research purposes. Ensure compliance with DICOM standards and applicable regulations for medical use.

$basePath = "C:\temp\train\train"
$imagesPath = Join-Path $basePath "images"
$labelsPath = Join-Path $basePath "labels"

# Get all image files (adjust extension if needed)
$imageFiles = Get-ChildItem -Path $imagesPath -File | Sort-Object Name

$counter = 1
foreach ($image in $imageFiles) {
    $nameNoExt = [System.IO.Path]::GetFileNameWithoutExtension($image.Name)
    $ext = $image.Extension
    $newName = "wires-image-{0:D3}{1}" -f $counter, $ext
    $newLabelName = "wires-image-{0:D3}.txt" -f $counter

    # Rename image
    Rename-Item -Path $image.FullName -NewName $newName

    # Rename corresponding label
    $labelPath = Join-Path $labelsPath "$nameNoExt.txt"
    if (Test-Path $labelPath) {
        Rename-Item -Path $labelPath -NewName $newLabelName
    }
    $counter++
}
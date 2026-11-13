Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTaskGeneric = [System.WindowsRuntimeSystemExtensions].GetMethods() | ? { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' }

function Await($op, $type) {
    $m = $asTaskGeneric.MakeGenericMethod($type)
    $t = $m.Invoke($null, @($op))
    $t.Wait()
    return $t.Result
}

[Windows.Globalization.Language, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapDecoder, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.StorageFile, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null

function Run-Ocr-Detailed($filePath) {
    Write-Output "=================================================="
    Write-Output "DETAILED OCR FOR: $filePath"
    Write-Output "=================================================="
    $op1 = [Windows.Storage.StorageFile]::GetFileFromPathAsync($filePath)
    $file = Await $op1 ([Windows.Storage.StorageFile])
    
    $op2 = $file.OpenAsync([Windows.Storage.FileAccessMode]::Read)
    $stream = Await $op2 ([Windows.Storage.Streams.IRandomAccessStream])
    
    $op3 = [Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)
    $decoder = Await $op3 ([Windows.Graphics.Imaging.BitmapDecoder])
    
    $op4 = $decoder.GetSoftwareBitmapAsync()
    $bitmap = Await $op4 ([Windows.Graphics.Imaging.SoftwareBitmap])
    
    $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
    $op5 = $engine.RecognizeAsync($bitmap)
    $ocrResult = Await $op5 ([Windows.Media.Ocr.OcrResult])
    
    foreach ($line in $ocrResult.Lines) {
        $r = $line.BoundingRect
        Write-Output ("[{0:0}, {1:0}, {2:0}, {3:0}] {4}" -f $r.X, $r.Y, $r.Width, $r.Height, $line.Text)
    }
}

$files = @(
    (Resolve-Path 'ref_sec1_header_hero.png').Path,
    (Resolve-Path 'ref_sec2_about.png').Path,
    (Resolve-Path 'ref_sec3_projects.png').Path,
    (Resolve-Path 'ref_sec4_process.png').Path,
    (Resolve-Path 'ref_sec5_footer.png').Path
)

foreach ($f in $files) {
    Run-Ocr-Detailed $f
}

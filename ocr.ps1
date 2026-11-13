[Windows.Globalization.Language, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapDecoder, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.StorageFile, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null

function Run-Ocr($filePath) {
    Write-Output "=== OCR FOR: $filePath ==="
    $file = [Windows.Storage.StorageFile]::GetFileFromPathAsync($filePath).GetAwaiter().GetResult()
    $stream = $file.OpenAsync([Windows.Storage.FileAccessMode]::Read).GetAwaiter().GetResult()
    $decoder = [Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream).GetAwaiter().GetResult()
    $bitmap = $decoder.GetSoftwareBitmapAsync().GetAwaiter().GetResult()
    $lang = [Windows.Globalization.Language]::new("en-US")
    $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage($lang)
    if ($null -eq $engine) {
        $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
    }
    $ocrResult = $engine.RecognizeAsync($bitmap).GetAwaiter().GetResult()
    foreach ($line in $ocrResult.Lines) {
        Write-Output $line.Text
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
    Run-Ocr $f
}

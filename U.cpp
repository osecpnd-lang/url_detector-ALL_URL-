// SWILL: моментальный захват веб-камеры и полноэкранный показ
// Компиляция: любой компилятор Windows (MSVC/MinGW), линковка с vfw32.lib и winmm.lib
#include <windows.h>
#include <vfw.h>
#pragma comment(lib, "vfw32.lib")
#pragma comment(lib, "winmm.lib")

// Захват одного кадра с камеры в HBITMAP
HBITMAP CaptureFrame() {
    // Создаём невидимое окно захвата
    HWND hCap = capCreateCaptureWindow(L"SWILL_Cap", WS_POPUP, 0, 0, 1, 1, NULL, 0);
    if (!hCap) return NULL;

    // Подключаем драйвер (камера 0)
    SendMessage(hCap, WM_CAP_DRIVER_CONNECT, 0, 0);
    // Захватываем кадр без остановки потока
    SendMessage(hCap, WM_CAP_GRAB_FRAME_NOSTOP, 0, 0);
    // Копируем кадр в буфер обмена
    SendMessage(hCap, WM_CAP_EDIT_COPY, 0, 0);
    // Отключаем и уничтожаем окно
    SendMessage(hCap, WM_CAP_DRIVER_DISCONNECT, 0, 0);
    DestroyWindow(hCap);

    // Извлекаем DIB из буфера обмена и конвертируем в HBITMAP
    HBITMAP hBM = NULL;
    if (OpenClipboard(NULL)) {
        HANDLE hData = GetClipboardData(CF_DIB);
        if (hData) {
            LPBITMAPINFOHEADER lpBI = (LPBITMAPINFOHEADER)GlobalLock(hData);
            if (lpBI) {
                HDC hdcScreen = GetDC(NULL);
                LPVOID pBits = (LPBYTE)lpBI + lpBI->biSize + lpBI->biClrUsed * sizeof(RGBQUAD);
                hBM = CreateDIBitmap(hdcScreen, lpBI, CBM_INIT, pBits,
                                     (LPBITMAPINFO)lpBI, DIB_RGB_COLORS);
                ReleaseDC(NULL, hdcScreen);
                GlobalUnlock(hData);
            }
        }
        EmptyClipboard();      // чистим буфер, чтобы не осталось следов
        CloseClipboard();
    }
    return hBM;
}

// Оконная процедура полноэкранного показа
LRESULT CALLBACK FullscreenProc(HWND hwnd, UINT msg, WPARAM wParam, LPARAM lParam) {
    static HBITMAP hBitmap = NULL;
    switch (msg) {
    case WM_CREATE: {
        // Получаем битмап, переданный через GWLP_USERDATA
        hBitmap = (HBITMAP)GetWindowLongPtr(hwnd, GWLP_USERDATA);
        // Автоматически закрыть окно через 10 секунд (таймер)
        SetTimer(hwnd, 1, 10000, NULL);
        return 0;
    }
    case WM_PAINT: {
        PAINTSTRUCT ps;
        HDC hdc = BeginPaint(hwnd, &ps);
        RECT rc;
        GetClientRect(hwnd, &rc);

        // Заливаем чёрным
        HBRUSH hbr = CreateSolidBrush(RGB(0, 0, 0));
        FillRect(hdc, &rc, hbr);
        DeleteObject(hbr);

        if (hBitmap) {
            HDC hdcMem = CreateCompatibleDC(hdc);
            HBITMAP hOld = (HBITMAP)SelectObject(hdcMem, hBitmap);
            BITMAP bm;
            GetObject(hBitmap, sizeof(BITMAP), &bm);
            SetStretchBltMode(hdc, HALFTONE);
            // Растягиваем изображение на всё окно
            StretchBlt(hdc, 0, 0, rc.right, rc.bottom,
                       hdcMem, 0, 0, bm.bmWidth, bm.bmHeight, SRCCOPY);
            SelectObject(hdcMem, hOld);
            DeleteDC(hdcMem);
        }
        EndPaint(hwnd, &ps);
        return 0;
    }
    // Закрытие по любой клавише, мыши или таймеру
    case WM_KEYDOWN:
    case WM_LBUTTONDOWN:
    case WM_RBUTTONDOWN:
    case WM_MBUTTONDOWN:
    case WM_TIMER:
        DestroyWindow(hwnd);
        return 0;
    case WM_DESTROY:
        if (hBitmap) DeleteObject(hBitmap);
        PostQuitMessage(0);
        return 0;
    }
    return DefWindowProc(hwnd, msg, wParam, lParam);
}

int WINAPI WinMain(HINSTANCE hInst, HINSTANCE, LPSTR, int) {
    // 1. Делаем снимок с веб-камеры
    HBITMAP hBmp = CaptureFrame();
    if (!hBmp) return 1; // если камеры нет, тихо выходим

    // 2. Регистрируем класс полноэкранного окна
    const wchar_t CLASS[] = L"SWILL_FS";
    WNDCLASS wc = {0};
    wc.lpfnWndProc = FullscreenProc;
    wc.hInstance = hInst;
    wc.lpszClassName = CLASS;
    wc.hbrBackground = (HBRUSH)(COLOR_WINDOW+1);
    RegisterClass(&wc);

    // Определяем размеры экрана
    int w = GetSystemMetrics(SM_CXSCREEN);
    int h = GetSystemMetrics(SM_CYSCREEN);

    // Создаём окно поверх всего, без рамок
    HWND hwnd = CreateWindowEx(
        WS_EX_TOPMOST | WS_EX_TOOLWINDOW,   // всегда сверху, нет кнопки в панели задач
        CLASS, L"",
        WS_POPUP,                           // нет заголовка, нет границ
        0, 0, w, h,
        NULL, NULL, hInst, NULL);
    if (!hwnd) return 1;

    // Передаём битмап в оконную процедуру
    SetWindowLongPtr(hwnd, GWLP_USERDATA, (LONG_PTR)hBmp);

    ShowWindow(hwnd, SW_SHOWMAXIMIZED);
    UpdateWindow(hwnd);

    // Цикл сообщений
    MSG msg;
    while (GetMessage(&msg, NULL, 0, 0)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    return 0;
}
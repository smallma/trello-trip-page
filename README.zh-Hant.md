# Trello Trip Page

[English](README.md) · **正體中文** · [日本語](README.ja.md)

把 Trello 旅遊看板整理成**一份手機就能讀的 HTML 行程表**。出發前傳給旅伴，路上離線打開，也能發佈到 Vercel，分享一個網址。

![同一趟虛構的玻璃港旅行，分別以英文、正體中文與日文顯示](docs/preview.png)

回程末班船是 16:40，這個時間直接寫在當天標題下。點開才看碼頭、航程和燈塔的故事。訂票、查班次、看風浪，還沒確定的事都收在頁尾，出發前一項項勾掉。

## 一分鐘試跑

從 **Code → Download ZIP** 下載並解壓縮，在資料夾裡開啟終端機。電腦有 Python 3.9 以上就能執行，所有功能只用 Python 標準函式庫產生頁面。

```sh
python3 scripts/render.py examples/zh-Hant.json public/index.html
```

用瀏覽器開啟 `public/index.html`，試著展開一天、讀景點故事，再勾一項待辦。行程可以離線閱讀，開官方連結才需要網路。瀏覽器允許本機儲存時，勾選進度會留在同一個瀏覽器。

## 換成自己的 Trello 看板

用能讀取檔案的程式助理開啟這個資料夾，或將整份專案以 `trello-trip-page/` 放進助理的技能目錄。透過已授權的 Trello 連接器提供看板網址，也可以交給助理一份本機 Trello JSON 匯出檔。

> 請照 SKILL.md，把我的 Trello 行程整理成正體中文手機頁。查官網確認公休日與回程末班車，分開列出互斥路線，把待確認的事放在頁尾，先存到本機。

助理負責讀卡片、用網頁工具查證和編寫[整理後的行程 JSON](docs/format.md)。Python 腳本把這份資料轉成網頁。也能直接修改[正體中文範例](examples/zh-Hant.json)。示範景點、班次和連結都是虛構的。

## 分享給旅伴

看板匯出檔、旅客姓名、票券和訂位代碼留在私人資料夾。檢查網頁文字與連結後，直接傳 HTML，或照 [Vercel 發佈指南](docs/publish.md)上線。

想留到下次旅行用，可以按 **Star** 收藏。遇到特殊的看板排法，也歡迎用虛構資料開 Issue 分享。

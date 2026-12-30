using System;
using System.IO;
using System.Drawing;
using System.Drawing.Text;
using System.Drawing.Drawing2D;
public class PanelArt {
 public static void Build(string dir){
 using(var bw=new BinaryWriter(File.Create(dir+@"\main\art.bin")))
 using(var b=new Bitmap(1024,600))
 using(var g=Graphics.FromImage(b)){
 g.InterpolationMode=InterpolationMode.HighQualityBicubic;
 g.DrawImage(Image.FromFile(dir+@"\night.png"),0,0,1024,600);
 g.TextRenderingHint=TextRenderingHint.AntiAliasGridFit;
 using(var font=new Font("Arial Black",74,FontStyle.Regular,GraphicsUnit.Pixel)){
 Console.WriteLine(font.Name);
 g.DrawString("PanelView",font,Brushes.White,126,154,StringFormat.GenericTypographic);
 }
 b.Save(dir+@"\preview.png",System.Drawing.Imaging.ImageFormat.Png);
 for(int y=0;y<600;y++)for(int x=0;x<1024;x++){var c=b.GetPixel(x,y);bw.Write((ushort)(((c.R>>3)<<11)|((c.G>>2)<<5)|(c.B>>3)));}
 foreach(int size in new int[]{16,19,25,34}){
 using(var f=new Font("Arial Black",size,FontStyle.Regular,GraphicsUnit.Pixel)){
 for(int i=32;i<127;i++){
 g.Clear(Color.Black);
 string s=((char)i).ToString();
 g.DrawString(s,f,Brushes.White,1,0,StringFormat.GenericTypographic);
 int w=i==32?size/3:(int)Math.Ceiling(g.MeasureString(s,f,128,StringFormat.GenericTypographic).Width);
 bw.Write((byte)w);
 for(int y=0;y<52;y++)for(int x=0;x<48;x++)bw.Write(b.GetPixel(x,y).R);
 }
 }
 }
 }
 }
}

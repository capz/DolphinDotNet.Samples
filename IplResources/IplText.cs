using System;
using Dolphin.Graphics;

internal sealed class IplText : IDisposable
{
    private readonly SampleText? fallback;
    private readonly Font? font;
    internal bool Original=>font!=null;
    internal IplText()
    {
        try{font=Font.FromSystem();}catch(NotSupportedException){}catch(InvalidOperationException){}
        if(font==null)fallback=new SampleText();
    }
    internal void Draw(Draw2D draw,string value,float x,float y,float height,Color32 color)
    {
        if(font!=null)draw.DrawText(font,value,new Vector2(x,y),color,height/font.CellHeight);
        else fallback!.Draw(draw,value,x,y,height/5,color);
    }
    public void Dispose(){font?.Dispose();fallback?.Dispose();}
}


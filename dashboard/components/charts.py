import plotly.express as px


# ----------------------------------
# GLOBAL THEME
# ----------------------------------

THEME = "plotly_white"

PRIMARY = "#2563eb"


# ----------------------------------
# LINE CHART
# ----------------------------------

def line_chart(data, x, y, title):

    fig = px.line(
        data,
        x=x,
        y=y,
        title=title,
        markers=True,
        template=THEME
    )

    fig.update_traces(
        line=dict(
            width=4
        ),
        marker=dict(
            size=8
        )
    )

    fig.update_layout(

        height=430,

        title_font_size=22,

        title_x=0.02,

        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        ),

        hovermode="x unified",

        xaxis_title="",

        yaxis_title="",

        plot_bgcolor="white",

        paper_bgcolor="white"
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False
    )

    fig.update_yaxes(
        gridcolor="#E5E7EB"
    )

    return fig


# ----------------------------------
# BAR CHART
# ----------------------------------

def bar_chart(data, x, y, title):

    fig = px.bar(
        data,
        x=x,
        y=y,
        title=title,
        template=THEME,
        text_auto=".2s"
    )

    fig.update_layout(

        height=430,

        title_font_size=22,

        title_x=0.02,

        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        ),

        xaxis_title="",

        yaxis_title="",

        plot_bgcolor="white",

        paper_bgcolor="white"
    )

    fig.update_traces(
        marker_line_width=0
    )

    fig.update_xaxes(
        showgrid=False
    )

    fig.update_yaxes(
        gridcolor="#E5E7EB"
    )

    return fig


# ----------------------------------
# PIE CHART
# ----------------------------------

def pie_chart(data, names, values, title):

    fig = px.pie(
        data,
        names=names,
        values=values,
        title=title,
        hole=0.55,
        template=THEME
    )

    fig.update_layout(

        height=430,

        title_font_size=22,

        title_x=0.02,

        legend_title=""
    )

    return fig


# ----------------------------------
# HORIZONTAL BAR
# ----------------------------------

def horizontal_bar(data, x, y, title):

    fig = px.bar(
        data,
        x=x,
        y=y,
        orientation="h",
        title=title,
        template=THEME,
        text_auto=".2s"
    )

    fig.update_layout(

        height=430,

        title_font_size=22,

        title_x=0.02,

        xaxis_title="",

        yaxis_title=""
    )

    return fig